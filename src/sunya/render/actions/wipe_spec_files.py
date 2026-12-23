from sunya.render.rules.get_markdown_signature import get_markdown_signature


def wipe_spec_files(file_writer, package, doc_types):
    for dir_name in [*doc_types, "modules"]:
        for file in (file_writer.output_dir / package / dir_name).rglob("*.md"):
            # Check whether the first line contains the signature
            with open(file, "r") as f:
                first_line = f.readline().strip()
                if get_markdown_signature().strip() in first_line:
                    file.unlink()
