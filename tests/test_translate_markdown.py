import io
import json
import os
import re
import sys
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import translate_markdown as tm  # noqa: E402

FOLDERS = ["CKA/cheatsheet", "CKA/learning", "CKA/simulated"]
TERMS = tm.read_terms(ROOT / tm.TERMS_PATH)


def fake_text(xml):
    """Simula uma tradução: altera toda palavra fora das tags protegidas."""
    pieces = re.split(r"(<x .*?</x>|<[^>]+>|&\w+;)", xml)
    return "".join(
        piece if index % 2 else re.sub(r"[^\W\d_]{2,}", lambda m: m[0] + "ção", piece)
        for index, piece in enumerate(pieces)
    )


class FakeTranslator:
    def __init__(self, change=fake_text, quota=None, error=tm.QuotaExceeded):
        self.change, self.quota, self.error, self.sent = change, quota, error, []

    def __call__(self, texts, context):
        if self.quota is not None and len(self.sent) >= self.quota:
            raise self.error("teste")
        self.sent += texts
        return [self.change(text) for text in texts]


def block(text, language="bash"):
    return f"```{language}\n{text}\n```\n"


def units(source):
    return [unit.text for unit in tm.parse(source).units]


def xml(text, kind=tm.MARKDOWN, **options):
    payload = tm.Protector(TERMS, **options).protect(text, kind)
    return payload and payload.xml


def literals(text, kind=tm.MARKDOWN, **options):
    payload = tm.Protector(TERMS, **options).protect(text, kind)
    return {value for value in payload.table.values() if isinstance(value, str)}


class Repository(unittest.TestCase):
    """Repositório temporário para testar a execução completa."""

    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.write(tm.TERMS_PATH, "Pod\n")
        (self.root / "docs").mkdir()

    def write(self, path, text):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")

    def read(self, path):
        return (self.root / path).read_text(encoding="utf-8")

    def exists(self, path):
        return (self.root / path).exists()

    def run_pipeline(self, translator=None, **options):
        self.translator = translator or FakeTranslator()
        self.log = []
        self.pipeline = tm.Pipeline(self.root, ["docs"], self.translator,
                                    repository="dono/repo", log=self.log.append)
        return self.pipeline.run(**options)


class SelectionTest(Repository):
    def test_folders(self):
        self.assertEqual(tm.read_folders('["a", "b"]'), ["a", "b"])
        for invalid in (None, "", "a", "[]", '"a"', "[1]"):
            with self.subTest(invalid), self.assertRaises(tm.TranslationError):
                tm.read_folders(invalid)

    def test_names_and_scope(self):
        for path in ("docs/a.en.md", "docs/sub/b.md", "docs/c.pt-BR.md", "fora/d.md"):
            self.write(path, "text\n")
        self.assertEqual(tm.find_sources(self.root, ["docs"]), {
            "docs/a.en.md": "docs/a.pt-BR.md",
            "docs/sub/b.md": "docs/sub/b.pt-BR.md",
        })

    def test_missing_folder(self):
        with self.assertRaisesRegex(tm.TranslationError, "inexistente"):
            tm.find_sources(self.root, ["inexistente"])

    def test_folder_outside_repository(self):
        with self.assertRaises(tm.TranslationError):
            tm.find_sources(self.root, [".."])

    def test_conflict(self):
        self.write("docs/guia.md", "a\n")
        self.write("docs/guia.en.md", "a\n")
        with self.assertRaisesRegex(tm.TranslationError, "mesmo arquivo"):
            tm.find_sources(self.root, ["docs"])


class ClassifierTest(unittest.TestCase):
    def test_real_files_are_rebuilt_byte_by_byte(self):
        sources = tm.find_sources(ROOT, FOLDERS)
        self.assertTrue(sources)
        for source in sources:
            with self.subTest(source):
                text = (ROOT / source).read_bytes().decode()
                self.assertEqual(tm.parse(text).render(), text)

    def test_line_endings_are_preserved(self):
        for text in ("# Title\r\n\r\ntext\r\n", "no newline", "", "```\nopen"):
            self.assertEqual(tm.parse(text).render(), text)

    def test_markdown(self):
        self.assertEqual(
            units("# 🚀 Backing Up\n\n- [ ] Run it\n> A quote\n\n| Item | Detail |\n|---|---|\n| Tasks | 15 |\n"),
            ["Backing Up", "Run it", "A quote", "Item", "Detail", "Tasks"],
        )

    def test_translated_comments(self):
        for line in (
            "# Prevents new Pods from being scheduled",
            "    # List all Pods",
            "# NOTE: it stays Pending until a Pod uses this PVC",
            "# Backend:",
            "# - restart the kubelet",
            "# while Gateways control where traffic enters the cluster.",
            "# -A appends a rule to the end of a chain",
            "• Mounts Volumes: Ensures storage is mounted",
            "👉 Control Plane of the cluster",
        ):
            with self.subTest(line):
                self.assertEqual(len(units(block(line))), 1)

    def test_protected_lines(self):
        for line in (
            "kubectl get pods",
            "NAME    READY   STATUS",
            "The PVC is requested by the Pod",
            "# k port-forward pod/<pod-name> <my-port>:<app-port>",
            "# kubectl create -f first.yaml",
            "# ping -c 2 nginx-1.nginx",
            "# - weight: 1",
            "#     tolerationSeconds: 600",
            "#  preference:",
            "# for i in $(seq 3); do echo $i; done",
            "# /tmp/exam/kustomize/base/deployment.yaml",
            "# master01   2048     3      10.100.100.11    jammy.img",
            "#!/usr/bin/env bash",
            "#-----------",
            "kubectl get pods # list the pods",
        ):
            with self.subTest(line):
                self.assertEqual(units(block(line)), [])

    def test_heredoc(self):
        text = "cat <<'EOF' > a\n# This is part of the file\nEOF\n# This is a comment"
        self.assertEqual(units(block(text)), ["This is a comment"])

    def test_here_string_is_not_heredoc(self):
        text = "base64 -d <<< $token\n# This is a comment"
        self.assertEqual(units(block(text)), ["This is a comment"])

    def test_banner_and_arrow(self):
        banner = tm.parse(block("#==== Secrets From File ====")).units[0]
        self.assertEqual((banner.text, banner.render("X")), ("Secrets From File", "#==== X ===="))
        arrow = tm.parse(block("# minAvailable   => minimum number of Pods")).units[0]
        self.assertEqual(arrow.render("X"), "# minAvailable   => X")
        command = tm.parse(block('# curl 10.0.0.1 -H "Host: a" => this forces the header')).units[0]
        self.assertEqual(command.render("X"), '# curl 10.0.0.1 -H "Host: a" => X')

    def test_bullet_key(self):
        unit = tm.parse(block("• filter – Eliminates nodes")).units[0]
        self.assertEqual(unit.render("X"), "• filter – X")

    def test_text_block(self):
        self.assertEqual(
            units(block("Create a Pod\n- Storage Class: standard\nkubectl get pods\nspec:\n  role: db", "text")),
            ["Create a Pod", "Storage Class: standard"],
        )

    def test_unclosed_fence(self):
        self.assertTrue(tm.parse("```bash\nls\n").unclosed_fence)

    def test_no_known_command_is_translatable(self):
        command = re.compile(r"^(kubectl|k|etcdctl|kubeadm|helm|curl|systemctl) (?!and |is |proxy \(not)\S+")
        for source in tm.find_sources(ROOT, FOLDERS):
            for unit in tm.parse((ROOT / source).read_text(encoding="utf-8")).units:
                if unit.kind != tm.MARKDOWN:
                    self.assertIsNone(command.match(unit.text), f"{source}: {unit.text}")


class SentenceTest(unittest.TestCase):
    def test_join_and_wrap_keep_prefix_and_indentation(self):
        text = "   # The control plane hosts several components, including the scheduler\n   # and a storage system"
        unit = tm.parse(block(text)).units[0]
        self.assertEqual(unit.lines, 2)
        self.assertIn("scheduler and a storage", unit.text)
        lines = unit.render("palavra " * 30).splitlines()
        self.assertGreater(len(lines), 1)
        for line in lines:
            self.assertTrue(line.startswith("   # palavra"))
            self.assertLessEqual(len(line), 80)

    def test_list_continuation_is_indented(self):
        unit = tm.parse(block("# - first part of the sentence\n#   and the second part")).units[0]
        lines = unit.render("palavra " * 30).splitlines()
        self.assertTrue(lines[0].startswith("# - palavra"))
        self.assertTrue(lines[1].startswith("#   palavra"))

    def test_not_joined(self):
        for text in (
            "# A sentence ends here.\n# another one",
            "# Title\n# Another title",
            "# To see it, run\n# kubectl get pods",
            "# First\n#\n# second",
            "# First\n#     indented differently",
        ):
            with self.subTest(text):
                self.assertTrue(all(u.lines == 1 for u in tm.parse(block(text)).units))

    def test_forced_line_break_is_kept(self):
        source = "first line  \nsecond line\n"
        self.assertEqual(tm.parse(source).render(lambda unit: unit.text), source)


class ProtectionTest(unittest.TestCase):
    def test_round_trip(self):
        for text in (
            "Use `a < b && c` & <pod-name>",
            "See [the **docs** for `x`](../a.md#b) now",
            "***NOTE: run this script.***",
            "Open https://kubernetes.io/docs. Then stop",
        ):
            with self.subTest(text):
                payload = tm.Protector(TERMS).protect(text)
                self.assertEqual(tm.restore(payload, payload.xml), text)

    def test_literals(self):
        cases = {
            "Use `kubectl get` here": "`kubectl get`",
            "Run it against <pod-name> & more": "<pod-name>",
            "Open https://kubernetes.io/docs. Then stop": "https://kubernetes.io/docs",
            "Set $HOME first": "$HOME",
            "Saved to **/backup/etcd.db**.": "/backup/etcd.db",
            "Use the --as flag": "--as",
            "The ReadWriteOnce mode": "ReadWriteOnce",
            "Create an HTTPRoute now": "HTTPRoute",
            "Set disk=ssd before": "disk=ssd",
        }
        for text, literal in cases.items():
            with self.subTest(text):
                self.assertIn(literal, literals(text))

    def test_ordinary_words_are_translated(self):
        text = "A read-only volume (e.g. some cloud disks) is mounted, etc."
        self.assertEqual(xml(text), text)

    def test_identifier_seen_in_code(self):
        self.assertIn("kube-proxy", literals("The kube-proxy runs", identifiers={"kube-proxy"}))

    def test_terms(self):
        self.assertIn("taint", literals("Add a taint to the node"))
        self.assertIn("Pods", literals("List all Pods here"))
        self.assertEqual(xml("They were clustered"), "They were clustered")

    def test_nothing_left_to_translate(self):
        for text in ("`kubectl`", "StatefulSet", "Pods", "https://a.io/b"):
            self.assertIsNone(xml(text))

    def test_exam_values(self):
        text = "Create a Pod named data-pod using the nginx image that mounts at /usr/share/nginx/html."
        self.assertLessEqual({"data-pod", "nginx", "/usr/share/nginx/html"}, literals(text, tm.TEXT))
        cases = {
            "Storage Class: standard": "standard",
            "Create a deployment named web now": "web",
            "Use the StorageClass cold for it": "cold",
            "Create it in namespace limits with:": "limits",
            "It runs the command sleep 3600.": "sleep 3600",
            "Save the output of kubectl rollout history deployment a -n b to /tmp/x": "kubectl rollout history deployment a -n b",
            "Set key a.html and value Welcome to Production, then": "Welcome to Production",
            "Solve it on instance: ssh ckad9999": "ssh ckad9999",
        }
        for text, literal in cases.items():
            with self.subTest(text):
                self.assertIn(literal, literals(text, tm.TEXT))

    def test_names_are_kept_in_the_whole_document(self):
        self.assertEqual(literals("Allow web to call api", tm.TEXT, names={"web", "api"}), {"web", "api"})

    def test_damaged_answers_are_rejected(self):
        payload = tm.Protector(TERMS).protect("Use `a` and **b c** now")
        for answer in (
            "Use agora",
            payload.xml + '<x i="0">`a`</x>',
            payload.xml.replace('i="0"', 'i="9"'),
            payload.xml + "<",
            payload.xml + " | ",
        ):
            with self.subTest(answer):
                self.assertIsNone(tm.restore(payload, answer))

    def test_deepl_artifacts_are_repaired(self):
        cases = (
            ("All DaemonSets are ideal", 'Os <x i="0">DaemonSets</x>s são ideais', "Os DaemonSets são ideais"),
            ("Added in v1.18 as beta", 'No v<x i="0">v1.18</x>, beta', "No v1.18, beta"),
            ("The Pod runs", 'O <x i="0">Pod</x> executa', "O Pod executa"),
            ("Keep one nodeSelector entry", 'Mantenha `<x i="0">nodeSelector</x>` e “E”', 'Mantenha nodeSelector e "E"'),
        )
        for source, answer, expected in cases:
            payload = tm.Protector(TERMS).protect(source)
            with self.subTest(source):
                self.assertEqual(tm.restore(payload, answer), expected)

    def test_glued_and_looping_answers_are_rejected(self):
        payload = tm.Protector(TERMS).protect("The Pods run on the cluster")
        self.assertEqual(tm.restore(payload, 'Os <x i="0">Pods</x> no <x i="1">cluster</x>'), "Os Pods no cluster")
        for answer in ('O<x i="0">Pods</x> no <x i="1">cluster</x>',
                       'Os <x i="0">Pods</x> no <x i="1">cluster</x>e',
                       'Os <x i="0">Pods</x>' + " do que é" * 5 + ' <x i="1">cluster</x>'):
            with self.subTest(answer):
                self.assertIsNone(tm.restore(payload, answer))
        plural = tm.Protector(["Node"]).protect("The Node IPs")
        self.assertEqual(tm.restore(plural, 'IPs dos <x i="0">Node</x>s'), "IPs dos Nodes")

    def test_minimal_protection_requires_resource_names(self):
        payload = tm.Protector(TERMS).protect("With preemptionPolicy set in `a`", minimal=True)
        self.assertIn("preemptionPolicy", payload.xml)
        self.assertIsNone(tm.restore(payload, 'Com a política em <x i="0">`a`</x>'))
        self.assertIsNotNone(tm.restore(payload, 'Com preemptionPolicy em <x i="0">`a`</x>'))

    def test_ordinary_words_around_exam_nouns(self):
        for text in ("Use a different image tag", "In the dev namespace only", "Deploy it on-premises now"):
            with self.subTest(text):
                self.assertFalse({"different", "only", "on-premises"} & literals(text, tm.TEXT))
        self.assertIn("disktype=ssd", literals("Add a label such as 'disktype=ssd' to it", tm.TEXT))

    def test_quoted_commands(self):
        self.assertIn(" kubectl create daemonset ", literals("There is no ( kubectl create daemonset ) subcommand"))
        self.assertIn("k get pods", literals("Jobs are visible with k get pods now"))
        self.assertIn('"Node Selector"', literals('Both are in "Node Selector" now'))
        self.assertNotIn("kubectl and kubelet", literals("Update them (kubectl and kubelet) now"))

    def test_reordered_answer_is_accepted(self):
        payload = tm.Protector(TERMS).protect("Use `a` or `b` now")
        self.assertEqual(
            tm.restore(payload, 'Agora <x i="1">`b`</x> ou <x i="0">`a`</x>'), "Agora `b` ou `a`")


class ServiceTest(Repository):
    def test_batches_respect_limits(self):
        payloads = [(tm.Payload("a" * 3000, {}, ""), "título") for _ in range(120)]
        result = list(tm.batches(payloads))
        self.assertEqual(sum(len(batch) for _, batch in result), 120)
        for _, batch in result:
            self.assertLessEqual(len(batch), tm.MAX_TEXTS)
            self.assertLess(sum(len(p.xml) for p in batch), 128 * 1024)

    def test_batches_are_grouped_by_context(self):
        payloads = [(tm.Payload(str(i), {}, ""), f"t{i % 2}") for i in range(4)]
        self.assertEqual([(c, len(b)) for c, b in tm.batches(payloads)], [("t0", 2), ("t1", 2)])

    def test_deepl_call(self):
        client = mock.Mock()
        client.get_usage.return_value.character = mock.Mock(count=1, limit=2)
        client.translate_text.return_value = [mock.Mock(text="oi")]
        library = mock.Mock(DeepLException=type("E", (Exception,), {}))
        for name in ("QuotaExceeded", "TooManyRequests", "Authorization"):
            setattr(library, f"{name}Exception", type(name, (library.DeepLException,), {}))
        library.DeepLClient.return_value = client
        self.addCleanup(tm.deepl_translate.__dict__.clear)
        with mock.patch.dict(sys.modules, deepl=library), \
                mock.patch.dict(os.environ, DEEPL_AUTH_KEY="k"), mock.patch("builtins.print"), \
                mock.patch.object(tm.time, "sleep") as sleep:
            self.assertEqual(tm.deepl_translate(["hi"], "Título"), ["oi"])
            options = client.translate_text.call_args.kwargs
            self.assertEqual((options["target_lang"], options["context"], options["ignore_tags"]),
                             ("PT-BR", "Título", ["x"]))
            client.translate_text.side_effect = library.QuotaExceededException()
            with self.assertRaises(tm.QuotaExceeded):
                tm.deepl_translate(["hi"], "")
            client.translate_text.side_effect = library.AuthorizationException()
            with self.assertRaises(tm.TranslationError):
                tm.deepl_translate(["hi"], "")
            client.translate_text.side_effect = library.DeepLException("fora do ar")
            with self.assertRaises(tm.ServiceUnavailable):
                tm.deepl_translate(["hi"], "")
            busy = library.TooManyRequestsException()
            client.translate_text.side_effect = [busy, busy, [mock.Mock(text="oi")]]
            self.assertEqual(tm.deepl_translate(["hi"], ""), ["oi"])
            sleep.assert_any_call(tm.RETRY_WAITS[1])
            client.translate_text.side_effect = busy
            with self.assertRaises(tm.ServiceUnavailable):
                tm.deepl_translate(["hi"], "")

    def test_missing_key(self):
        self.write("docs/a.md", "Some text\n")
        with mock.patch.dict(os.environ, clear=True):
            with self.assertRaisesRegex(tm.TranslationError, "DEEPL_AUTH_KEY"):
                self.run_pipeline(tm.deepl_translate)
        self.assertFalse(self.exists("docs/a.pt-BR.md"))
        self.assertFalse(self.exists(".translation"))

    def test_error_exit_code(self):
        with mock.patch.dict(os.environ, clear=True), redirect_stderr(io.StringIO()) as output:
            self.assertEqual(tm.main([]), 1)
        self.assertIn("FOLDERS_TRANSLATE", output.getvalue())

    def test_glued_answer_is_retried_with_fewer_tags(self):
        self.write("docs/a.md", "Create a Pod here\n")
        glue = FakeTranslator(lambda text: fake_text(text).replace("</x>", "</x>o"))
        self.assertEqual(self.run_pipeline(glue), 0)
        self.assertEqual(glue.sent, ['Create a <x i="0">Pod</x> here', "Create a Pod here"])
        self.assertNotIn("Podo", self.read("docs/a.pt-BR.md"))
        self.assertIn("Createção", self.read("docs/a.pt-BR.md"))
        self.assertEqual(self.pipeline.warnings, [])
        (self.root / "docs/a.pt-BR.md").unlink()
        self.run_pipeline()
        self.assertEqual(self.translator.sent, [])

    def test_damaged_answer_keeps_english_and_is_not_sent_again(self):
        self.write("docs/a.md", "Use `kubectl` here\n\nAnother text\n")
        drop = FakeTranslator(lambda text: re.sub(r"<x .*?</x>", "", fake_text(text)))
        self.assertEqual(self.run_pipeline(drop), 0)
        output = self.read("docs/a.pt-BR.md")
        self.assertIn("Use `kubectl` here", output)
        self.assertIn("Anotherção", output)
        self.assertIn("mantido em inglês", self.pipeline.warnings[0])
        self.write("docs/a.md", "Use `kubectl` here\n\nNew text\n")
        self.run_pipeline()
        self.assertEqual(self.translator.sent, ["New text"])


class IncrementalTest(Repository):
    def test_second_run_sends_nothing(self):
        self.write("docs/a.md", "# Title\n\nSome text\n")
        self.assertEqual(self.run_pipeline(), 0)
        self.assertEqual(len(self.translator.sent), 2)
        self.write("docs/a.pt-BR.md", "editado à mão\n")
        self.assertEqual(self.run_pipeline(), 0)
        self.assertEqual(self.translator.sent, [])
        self.assertEqual(self.read("docs/a.pt-BR.md"), "editado à mão\n")

    def test_changed_paragraph(self):
        self.write("docs/a.md", "First text.\n\nSecond text.\n")
        self.run_pipeline()
        self.write("docs/a.pt-BR.md", "editado à mão\n")
        self.write("docs/a.md", "First text.\n\nThird text.\n")
        self.run_pipeline()
        self.assertEqual(self.translator.sent, ["Third text."])
        self.assertIn("Firstção", self.read("docs/a.pt-BR.md"))
        self.assertEqual(len(json.loads(self.read(tm.CACHE_PATH))), 2)

    def test_changed_term(self):
        self.write("docs/a.md", "A taint here.\n\nAnother text.\n")
        self.run_pipeline()
        self.write(tm.TERMS_PATH, "Pod\ntaint\n")
        self.run_pipeline()
        self.assertEqual(self.translator.sent, ['A <x i="0">taint</x> here.'])
        self.assertIn(" taint ", self.read("docs/a.pt-BR.md"))

    def test_overrides(self):
        self.write("docs/a.md", "# Check\n\n[Check](#check)\n\nCheck the log\n\n| **Check** | b |\n|---|---|\n")
        self.run_pipeline()
        self.write(tm.OVERRIDES_PATH, '{"Check": "Verificar"}')
        self.assertEqual(self.run_pipeline(), 0, self.log)
        self.assertEqual(self.translator.sent, [])
        self.assertEqual(self.read("docs/a.pt-BR.md"), (
            "# Verificar\n\n[Verificar](#verificar)\n\nCheckção theção logção\n\n"
            "| **Verificar** | b |\n|---|---|\n"))

    def test_invalid_overrides(self):
        for content in ("{", "[]", '{"a": ""}', '{"a": 1}', '{"a": "b\\nc"}'):
            self.write(tm.OVERRIDES_PATH, content)
            with self.subTest(content), self.assertRaisesRegex(tm.TranslationError, "overrides"):
                self.run_pipeline()

    def test_missing_output_is_rebuilt_from_cache(self):
        self.write("docs/a.md", "Some text\n")
        self.run_pipeline()
        (self.root / "docs/a.pt-BR.md").unlink()
        self.run_pipeline()
        self.assertEqual(self.translator.sent, [])
        self.assertTrue(self.exists("docs/a.pt-BR.md"))

    def test_changes_accumulate_after_a_failure(self):
        self.write("docs/a.md", "Text one\n")
        with self.assertRaises(tm.TranslationError):
            self.run_pipeline(mock.Mock(side_effect=tm.TranslationError("falha")))
        self.write("docs/b.md", "Text two\n")
        self.run_pipeline()
        self.assertTrue(self.exists("docs/a.pt-BR.md") and self.exists("docs/b.pt-BR.md"))

    def test_rename_and_unknown_files(self):
        self.write("docs/a.en.md", "Some text\n")
        self.write("docs/manual.pt-BR.md", "feito à mão\n")
        self.run_pipeline()
        (self.root / "docs/a.en.md").rename(self.root / "docs/b.en.md")
        self.run_pipeline()
        self.assertEqual(self.translator.sent, [])
        self.assertFalse(self.exists("docs/a.pt-BR.md"))
        self.assertTrue(self.exists("docs/b.pt-BR.md"))
        self.assertTrue(self.exists("docs/manual.pt-BR.md"))
        self.assertEqual(list(json.loads(self.read(tm.MANIFEST_PATH))), ["docs/b.en.md"])

    def test_rename_with_same_output(self):
        self.write("docs/a.en.md", "Some text\n")
        self.run_pipeline()
        (self.root / "docs/a.en.md").rename(self.root / "docs/a.md")
        self.assertEqual(self.run_pipeline(), 0)
        self.assertTrue(self.exists("docs/a.pt-BR.md"))

    def test_single_file_and_dry_run(self):
        self.write("docs/a.md", "Text one\n")
        self.write("docs/b.md", "Text two\n")
        self.run_pipeline(dry_run=True)
        self.assertEqual(self.translator.sent, [])
        self.assertFalse(self.exists("docs/a.pt-BR.md"))
        self.run_pipeline(only="docs/a.md")
        self.assertTrue(self.exists("docs/a.pt-BR.md"))
        self.assertFalse(self.exists("docs/b.pt-BR.md"))
        with self.assertRaises(tm.TranslationError):
            self.run_pipeline(only="docs/c.md")


class LinkTest(Repository):
    def test_github_slugs(self):
        self.assertEqual(
            tm.anchors("# 🚀 Menu\n# 🚀 A - B / C\n## 1.1) Listing etcd\n## Same\n## Same\n```\n# no\n```\n"),
            ("-menu", "-a---b--c", "11-listing-etcd", "same", "same-1"),
        )

    def test_real_menus_match_slugs(self):
        pipeline = tm.Pipeline(ROOT, FOLDERS)
        for source in pipeline.sources:
            for url in tm.links(pipeline.read(source)):
                self.assertIsNone(pipeline.link_problem(url, source, {}), f"{source}: {url}")

    def test_links_follow_the_translation(self):
        self.write("docs/img.png", "")
        self.write("docs/a.en.md", (
            "# 🚀 Menu\n\n- [Same](#same)\n- [Other](#same-1)\n- [Doc](./b.md#some-title)\n"
            "- [Web](https://github.com/dono/repo/blob/main/docs/b.md)\n"
            "- [Site](https://kubernetes.io/docs#same)\n![alt](img.png)\n"
            "`[code](#same)`\n\n## Same\n\n## Same\n\n[Menu](#-menu)\n"))
        self.write("docs/b.md", "# Some Title\n")
        self.assertEqual(self.run_pipeline(), 0, self.log)
        output = self.read("docs/a.pt-BR.md")
        for link in ("](#sameção)", "](#sameção-1)", "](./b.pt-BR.md#someção-titleção)",
                     "blob/main/docs/b.pt-BR.md)", "](https://kubernetes.io/docs#same)",
                     "![alt](img.png)", "`[code](#same)`", "](#-menução)"):
            self.assertIn(link, output)

    def test_menu_item_reuses_the_heading_translation(self):
        self.write("docs/a.md", "- [1.1) Listing Members](#11-listing-members)\n\n## 1.1) Listing Members\n")
        self.assertEqual(self.run_pipeline(), 0, self.log)
        self.assertEqual(self.translator.sent, ["Listing Members"])
        self.assertIn("- [1.1) Listingção Membersção](#11-listingção-membersção)\n", self.read("docs/a.pt-BR.md"))

    def test_linking_file_is_updated_when_target_changes(self):
        self.write("docs/a.md", "[Doc](b.md#title)\n")
        self.write("docs/b.md", "# Title\n")
        self.run_pipeline()
        self.write("docs/b.md", "# New Title\n\n## Title\n")
        self.assertEqual(self.run_pipeline(), 0, self.log)
        self.write("docs/c.md", "Unrelated\n")
        self.write("docs/a.pt-BR.md", "editado à mão\n")
        self.run_pipeline()
        self.assertEqual(self.read("docs/a.pt-BR.md"), "editado à mão\n")

    def test_link_broken_in_the_original_is_a_warning(self):
        self.write("docs/a.md", "[Doc](missing.md) and [here](#nothing)\n")
        self.assertEqual(self.run_pipeline(), 0)
        self.assertEqual(len(self.pipeline.warnings), 2)

    def test_readme(self):
        self.write("docs/a.en.md", "Some text\n")
        self.write("README.md", "[A](https://github.com/dono/repo/blob/main/docs/a.pt-BR.md)\n")
        self.assertEqual(self.run_pipeline(), 0, self.log)
        self.write("README.md", "[B](docs/b.pt-BR.md)\n")
        self.write("docs/c.md", "Some text\n")
        self.assertEqual(self.run_pipeline(), 1)
        self.assertIn("docs/b.pt-BR.md", "".join(self.log))
        self.assertFalse(self.exists("docs/c.pt-BR.md"))
        self.assertEqual(self.run_pipeline(only="docs/c.md"), 0)


class ValidationTest(Repository):
    ORIGINAL = "# Title\n\n| a | b |\n|---|---|\n\n" + block(
        "# A comment here\nkubectl get pods\n# kubectl get nodes")

    def test_valid(self):
        self.assertEqual(self.errors(self.ORIGINAL.replace("A comment here", "Um comentário")), [])

    def errors(self, translated):
        return tm.validate_content(tm.parse(self.ORIGINAL), self.ORIGINAL, translated)

    def test_each_divergence(self):
        cases = {
            "comando": ("kubectl get pods", "kubectl obter pods"),
            "linha protegida": ("# kubectl get nodes", "# kubectl obter nós"),
            "títulos": ("# Title\n", "Title\n"),
            "blocos de código": ("```bash\n", "```bash\n```\n```bash\n"),
            "linhas de tabela": ("|---|---|\n", ""),
            "colunas": ("| a | b |", "| a |"),
        }
        for reason, (old, new) in cases.items():
            with self.subTest(reason):
                self.assertIn(reason, " ".join(self.errors(self.ORIGINAL.replace(old, new, 1))))

    def test_failure_writes_nothing(self):
        self.write("docs/a.md", "Some text\n")
        with mock.patch.object(tm, "validate_content", return_value=["motivo"]):
            self.assertEqual(self.run_pipeline(), 1)
        self.assertIn("docs/a.pt-BR.md: motivo", "".join(self.log))
        self.assertFalse(self.exists("docs/a.pt-BR.md"))
        self.assertFalse(self.exists(".translation"))

    def test_quota_saves_only_the_cache_and_resumes(self):
        self.write("docs/a.md", "# One title\n\nText one\n\n# Two title\n\nText two\n")
        self.assertEqual(self.run_pipeline(FakeTranslator(quota=2)), 3)
        self.assertIn("cota", "".join(self.log))
        self.assertFalse(self.exists("docs/a.pt-BR.md"))
        self.assertFalse(self.exists(tm.MANIFEST_PATH))
        done = len(json.loads(self.read(tm.CACHE_PATH)))
        self.assertGreater(done, 0)
        self.assertEqual(self.run_pipeline(), 0)
        self.assertEqual(len(self.translator.sent), 4 - done)

    def test_service_failure_saves_only_the_cache_and_resumes(self):
        self.write("docs/a.md", "# One title\n\nText one\n\n# Two title\n\nText two\n")
        down = tm.ServiceUnavailable
        self.assertEqual(self.run_pipeline(FakeTranslator(quota=0, error=down)), 3)
        self.assertFalse(self.exists(tm.CACHE_PATH))
        self.assertEqual(self.run_pipeline(FakeTranslator(quota=2, error=down)), 3)
        self.assertIn("falha no DeepL", "".join(self.log))
        self.assertFalse(self.exists("docs/a.pt-BR.md"))
        self.assertFalse(self.exists(tm.MANIFEST_PATH))
        done = len(json.loads(self.read(tm.CACHE_PATH)))
        self.assertGreater(done, 0)
        self.assertEqual(self.run_pipeline(), 0)
        self.assertEqual(len(self.translator.sent), 4 - done)

    def test_success_writes_everything(self):
        self.write("docs/a.md", "Some text\n")
        self.assertEqual(self.run_pipeline(), 0)
        for path in ("docs/a.pt-BR.md", tm.MANIFEST_PATH, tm.CACHE_PATH):
            self.assertTrue(self.exists(path))


class RealContentTest(Repository):
    def test_whole_repository_with_a_fake_translator(self):
        """Todos os arquivos reais passam pela validação de ponta a ponta."""
        self.write(tm.TERMS_PATH, "\n".join(TERMS))
        for source in tm.find_sources(ROOT, FOLDERS):
            self.write("docs/" + source, (ROOT / source).read_text(encoding="utf-8"))
        image = "CKA/learning/assets/architecture/kubernetes-architecture.png"
        self.write("docs/" + image, "")
        self.assertEqual(self.run_pipeline(), 0, self.log[-10:])
        self.assertEqual(self.pipeline.warnings, [])
        self.assertEqual(self.run_pipeline(), 0)
        self.assertEqual(self.translator.sent, [])


if __name__ == "__main__":
    unittest.main()
