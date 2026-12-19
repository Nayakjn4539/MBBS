---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 208
---

# Local invasion of Cancer

### Local Invasion of Cancer (Neoplasia)

Local invasion refers to the progressive infiltration, destruction, and penetration of surrounding normal tissues by a malignant tumor. Along with [[metastasis]], local invasion is the most reliable feature that distinguishes [[Tumors of Nasal Cavity#Malignant Tumors|malignant tumors]] from [[Tumors of Nasal Cavity#Benign Tumors|benign tumors]].

### Benign vs. Malignant Tumors: Growth Patterns

| Feature | Benign Tumors | Malignant Tumors |
| --- | --- | --- |
| **Growth Pattern** | Grow as cohesive, expansile masses. | Grow by progressive infiltration, invasion, and destruction of surrounding tissue. |
| **Capsule** | Frequently encapsulated by a rim of compressed fibrous tissue derived from the [[Pathogenesis of Atherosclerosis\|extracellular matrix]] (ECM). | Lack a well-defined capsule; poorly demarcated from surrounding normal tissue. |
| **Tissue Plane** | Form a discrete mass that is readily palpable, movable (nonfixed), and easily excisable by surgical enucleation. | Lack a clear tissue plane; fixed to surrounding structures, making simple enucleation impossible. |
| **Exceptions** | [[Hemangioma]]s are benign but unencapsulated and can permeate the site in which they arise. | Certain well-differentiated malignant tumors (e.g., [[follicular carcinoma]] of the thyroid) may appear partially encapsulated. |

### Characteristics and Routes of Local Invasion

As a malignant tumor expands, it tends to invade via the route of least resistance, though eventually, aggressive cancers recognize no anatomical boundaries.

*   **Common pathways of local extension:**
    *   Through tissue spaces.
    *   Permeation of lymphatic channels and [[blood vessels]]. 
    *   Thin-walled capillaries and veins are more easily invaded than thick-walled arteries.
    *   Growth along perineural spaces (e.g., [[adenoid cystic carcinoma]], [[prostatic adenocarcinoma]]).
    *   Penetration of bone by growing through nutrient foramina.
*   **Resistant tissues:** Dense compact [[Alveolar-Capillary Membrane|collagen]], elastic tissue, and cartilage are typically sufficiently resistant to tumor invasion.

> [!warning] Diagram Alert
> flowchart showing the routes of local tumor spread through tissue spaces, lymphatics, blood vessels, and perineural spaces

### Molecular Events in Invasion (Invasion of Extracellular Matrix)

Local invasion into the surrounding extracellular matrix is the critical first step in the invasion-metastatic cascade. To successfully breach the basement membrane and interstitial connective tissue, tumor cells undergo a series of molecular events:

1.  **Loosening of Intercellular Junctions:**
    *   Normal epithelial cells are held tightly together by cell adhesion molecules such as E-cadherin.
    *   Malignant cells lose E-cadherin function (e.g., via *CDH1* gene mutations), leading to the dissociation of cells from one another.
    *   *Classic examples of E-cadherin loss:* Diffuse gastric adenocarcinoma (resulting in linitis plastica) and invasive lobular carcinoma of the breast (growing in an Indian file/single-file pattern).

2.  **Degradation of the ECM:**
    *   Tumor cells (or induced host stromal cells) secrete proteases, such as matrix metalloproteinases (MMPs) and cathepsins.
    *   These enzymes degrade the structural components of the basement membrane and interstitial connective tissue, clearing a path for the invading tumor.

3.  **Attachment to Novel ECM Components:**
    *   The enzymatic cleavage of the ECM exposes novel binding sites. The tumor cells modify their surface integrins to adhere to these degraded ECM components.

4.  **Migration of Tumor Cells:**
    *   Tumor cells propel themselves through the degraded matrix. This movement is driven by autocrine motility factors and cleavage products of the matrix that act as chemoattractants.

### Sequence of Events: The Invasion-Metastatic Cascade

Once local invasion into the ECM is achieved, the tumor cells may progress to systemic spread. The sequence of events includes:
*   **Invasion of ECM:** The tumor breaches the basement membrane.
*   **Intravasation:** Tumor cells enter leaky blood vessels or lymphatic channels.
*   **Tumor Emboli Formation:** Once in the circulation, tumor cells interact with host [[lymphoid cells]] and [[platelets]] to form protective tumor cell emboli.
*   **Adhesion:** Emboli attach to the basement membrane of a distant vessel wall.
*   **Extravasation:** Tumor cells exit the vessel at a distant site.
*   **Metastatic Deposit:** The cells proliferate as a secondary colony, supported by neoangiogenesis (aided by factors like vascular endothelial growth factor and angiopoietins).

> [!warning] Diagram Alert
> step-by-step illustration of the invasion-metastatic cascade from a primary tumor breaching the basement membrane to forming a distant metastatic deposit

### Clinical Significance of Local Invasion

*   **Surgical Management:** Because malignant tumors lack a well-defined capsule and exhibit infiltrative borders, simple surgical enucleation is inadequate. A wide margin of normal-appearing tissue must be removed (often guided by intraoperative frozen section) to prevent local recurrence.
*   **Carcinoma In Situ (CIS):** This is a pre-invasive stage where epithelial cells exhibit severe malignant features (cellular anaplasia and dysplasia) but the basement membrane remains completely intact. Because the tumor cells have not yet breached the basement membrane, they lack access to blood vessels and lymphatics and therefore cannot metastasize.
*   **Morbidity and Mortality:** Local invasion can cause severe clinical consequences by destroying adjacent vital structures, causing obstruction, or precipitating fatal hemorrhage.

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
