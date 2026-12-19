---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 655
---

# Duct of Santorini

### Duct of Santorini (Accessory Pancreatic Duct)

**Overview**
The **Duct of Santorini** is the accessory duct of the [[pancreas]]. It serves as a secondary drainage channel for exocrine pancreatic secretions, functioning alongside the primary drainage pathway, the main pancreatic duct (Duct of Wirsung). 

> [!warning] Diagram Alert
> the formation of the main and accessory pancreatic ducts from the dorsal and ventral pancreatic buds opening into the duodenum

**Anatomical Course and Relations**
*   **Drainage Area:** The duct of Santorini primarily drains a relatively small, superior portion of the head of the pancreas.
*   **Termination:** It empties its contents into the second (descending) part of the [[duodenum]].
*   **Opening:** The duct opens specifically at the minor duodenal papilla.
*   **Relation to Major Papilla:** The minor duodenal papilla is located approximately 2 cm superior (above) to the major duodenal papilla, where the main pancreatic duct and bile duct open.
*   **Communication:** In a normal anatomical configuration, the accessory pancreatic duct usually communicates with the main pancreatic duct within the substance of the pancreas.

**Embryological Development**
The formation of the pancreatic ducts is tied to the rotation and fusion of the embryonic pancreatic buds during gut development:
*   **Origin:** The Duct of Santorini is derived exclusively from the proximal part of the duct of the dorsal pancreatic bud.
*   **Formation Process:** Normally, the distal part of the duct of the dorsal bud fuses with the duct of the ventral bud to form the main pancreatic duct (of Wirsung). The remaining proximal segment of the dorsal duct persists as the accessory pancreatic duct (of Santorini).

**Clinical Anatomy and Variations**
The ductal anatomy of the pancreas exhibits notable variations that can be observed via imaging techniques such as Magnetic Resonance Cholangiopancreatography (MRCP) or intraoperative cholangiograms:
*   **Normal Variant (Communicating):** The accessory duct communicates with the main pancreatic duct, serving as a dual drainage system.
*   **Normal Variant (Non-communicating):** There is no internal communication between the main pancreatic duct and a normally positioned accessory duct.
*   **Absence:** The accessory duct may be completely absent in some individuals.
*   **Pancreas Divisum:** This is a congenital anomaly where the ventral and dorsal pancreatic buds fail to fuse. As a result, the majority of the exocrine pancreas drains via a dominant dorsal duct (the Duct of Santorini) into the minor duodenal papilla, while a short ventral duct drains only a small portion into the major duodenal papilla.

**Historical Trivia**
The duct is named after the Italian anatomist *Giovanni Domenico Santorini (1681–1737)*. He is also associated with several other anatomical structures in the human body, including Santorini's cartilage (corniculate cartilage of the larynx), Santorini's concha (superior nasal concha), and Santorini's plexus of veins (located in the retropubic space).

*Mnemonic for Pancreatic Ducts:*
*   **W**irsung is the **W**hole (main) duct.
*   **S**antorini is the **S**mall (accessory) duct.

**Comparison of Pancreatic Ducts**

| Feature | Duct of Santorini | Duct of Wirsung |
| :--- | :--- | :--- |
| **Synonym** | Accessory pancreatic duct | Main pancreatic duct |
| **Opening Site** | Minor duodenal papilla | Major duodenal papilla (Ampulla of Vater) |
| **Embryological Origin** | Proximal part of the dorsal pancreatic duct | Distal part of dorsal duct + ventral duct |

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
