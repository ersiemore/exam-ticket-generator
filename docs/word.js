// Макет из template.docx подготавливает scripts/prepare_demo.py.
async function downloadWord(tickets) {
  const response = await fetch("word.zip");
  if (!response.ok) throw new Error("Не удалось загрузить шаблон Word");
  const files = fflate.unzipSync(new Uint8Array(await response.arrayBuffer()));
  const layout = JSON.parse(fflate.strFromU8(files["layout.json"]));
  delete files["layout.json"];

  function escapeXml(text) {
    return text.replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;");
  }

  const body = tickets.map((questions, index) => {
    const block = index % 5 === 0 ? layout.first : layout.following;
    return block.replace(/__(N|Q[0-2])__/g, (_, key) =>
      key === "N" ? String(index + 1) : escapeXml(questions[Number(key[1])])
    );
  }).join("");
  files["word/document.xml"] = fflate.strToU8(layout.header + body + layout.footer);

  const blob = new Blob([fflate.zipSync(files)], {
    type: "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
  });
  const link = document.createElement("a");
  link.href = URL.createObjectURL(blob);
  link.download = "tickets.docx";
  document.body.append(link);
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(link.href), 60000);
}
