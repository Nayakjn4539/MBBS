---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 474
---

# Spleen Physiology

### Spleen: Normal Structure and Physiology

#### Normal Anatomy and Structure
*   The [[spleen]] is the largest lymphoid organ of the body, normally weighing about 150 gm in an adult. 
*   It is located in the upper left quadrant of the abdomen, well protected by the 9th, 10th, and 11th ribs.
*   The surface of the spleen is covered by a layer of peritoneum, beneath which it is enclosed by a thin, glistening, slate-gray connective tissue capsule.
*   Connective tissue trabeculae extend from the capsule into the pulp of the organ, providing a supportive network.
*   **Blood Supply:** Blood enters the organ via the splenic artery, which divides into branches that traverse the trabeculae. These give rise to small branches called central arterioles. Blood from these arterioles empties partly into splenic venules (and then into the splenic vein) but largely into the vascular sinuses of the red pulp, eventually draining into the splenic venous system.
*   **Pulp Components:** The cut surface of the spleen reveals extensive red pulp dotted with gray specks, which represent the white pulp follicles. 
    *   **White Pulp:** Consists of an artery surrounded by an eccentric collar of [[T lymphocytes]] known as the periarteriolar lymphatic sheath. At intervals, this sheath expands to form lymphoid follicles containing primarily [[B lymphocytes]].

> [!warning] Diagram Alert
> Gross and microscopic anatomy of the spleen showing the capsule, trabeculae, red pulp, and white pulp with periarteriolar lymphatic sheath

#### Physiology and Functions
The spleen functions as an ingeniously designed filter for the blood and acts as a primary site for immune responses against blood-borne antigens. It is a lymphoreticular organ that performs four major physiological functions:

1.  **Immune Function:** Like other lymphoid tissues, the spleen is a critical component of the immune system. It serves as a site where B lymphocytes and T lymphocytes multiply and participate in active immune responses.
2.  **Blood Filtration and Clearance:** It plays an active and vital role in sequestering and removing effete, normal, and abnormal blood cells from the circulation.
3.  **Blood Flow Regulation:** The vasculature of the spleen is involved in the regulation of portal blood flow.
4.  **Extramedullary Haematopoiesis:** Under certain pathologic conditions, the spleen can revert to its fetal role and become a site for extramedullary haematopoiesis (blood cell production outside the bone marrow).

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
