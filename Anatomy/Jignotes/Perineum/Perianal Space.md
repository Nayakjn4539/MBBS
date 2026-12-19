---
status: pending
tags: []
subject: Anatomy
topic: Perineum
up: 751
---

# Perianal Space

**Definition and Location**
*   The **perianal space** is a shallow subcutaneous tissue compartment surrounding the lower part of the [[anal canal]]. 
*   It is located entirely below the white line of Hilton and is situated between the ischial tuberosity laterally and the subcutaneous portion of the [[external anal sphincter]] medially.

**Boundaries and Formation**
*   **Superiorly (Deep):** Bounded by the **perianal fascia**. This fascia acts as a transverse septum passing laterally from the lower end of the longitudinal muscle coat of the anal canal. It extends from the white line of Hilton medially to the pudendal canal laterally.
*   **Inferiorly (Superficial):** Skin of the perineal region.
*   **Function of Perianal Fascia:** It distinctly separates the shallow subcutaneous perianal space below from the much larger and deeper ischioanal space above.

> [!warning] Diagram Alert
> Coronal section of the anal canal showing the boundaries and contents of the perianal space and deep ischioanal space

**Structural Characteristics**
*   Unlike the deep ischioanal fossa, the perianal space is characteristically **small and shallow**.
*   The fat within the perianal space is **tightly arranged in small loculi**, partitioned by complete, tough fibrous septa derived from the conjoint longitudinal coat of the anal canal.

**Contents of the Perianal Space**
1.  **Fat** tightly packed within complete fibrous septa.
2.  **Lower fibres** of the external anal sphincter (specifically the subcutaneous part).
3.  **External rectal venous plexus** (external hemorrhoidal plexus).
4.  **Terminal branches** of the inferior rectal vessels and nerves.

*Mnemonic to remember the contents of the Perianal Space:* **FLEX**
*   **F**at (tightly packed in loculi)
*   **L**ower fibres of the external anal sphincter
*   **E**xternal rectal venous plexus
*   **X**-Terminal branches (cross-branches) of inferior rectal nerves and vessels

**Clinical Anatomy**
*   **Perianal Abscess:** Infections in the perianal space are **exquisitely painful**. Because the fat is tightly bound within small loculi formed by complete septa, any inflammatory swelling or pus accumulation rapidly increases tension within these closed compartments, leading to severe, throbbing pain. 
*   **Path of Pus Spread:** Due to the tough perianal fascia forming a roof over the space, pus tends to take the path of least resistance. It typically spreads:
    *   Medially towards the anal canal (rupturing at the white line of Hilton).
    *   Inferiorly, bursting directly through the surface of the perineal skin.
    *   *Note:* It rarely spreads upwards into the deep ischioanal space because the perianal fascia acts as a tough barrier.

**Comparison Between Perianal and Ischioanal Spaces**

| Feature | Perianal Space | Deep Ischioanal Space |
| :--- | :--- | :--- |
| **Location** | Superficial (below the perianal fascia) | Deep (above the perianal fascia) |
| **Fat Arrangement** | Tightly packed in small loculi | Loosely arranged in large loculi |
| **Fibrous Septa** | Complete and dense | Incomplete and delicate |
| **Pain on Infection** | Extremely painful (due to rapid high tension) | Least painful initially (swells easily without tension) |
| **Vascular Contents** | Terminal branches of inferior rectal vessels | Main trunks of inferior rectal vessels & pudendal canal |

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
