---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 765
---

# Choriocarcinoma of Testis

Choriocarcinoma of testis is a highly aggressive and malignant form of testicular cancer. It is categorized under nonseminomatous germ cell tumours (NSGCTs). Pure testicular choriocarcinoma is exceedingly rare; it is most commonly encountered as a component of mixed germ cell tumours.

#### Aetiopathogenesis and Origin
*   **Cell of Origin:** Arises from totipotential germ cells within the testis.
*   **Differentiation:** Tumour cells differentiate along trophoblastic lines, mimicking the cellular components of a developing placenta, but notably without forming true placental-type villi.
*   **Pathway:** Unlike gestational choriocarcinomas in females, testicular choriocarcinomas arise from a spontaneous germ cell pathway.

#### Gross Morphology (Macroscopic Features)
*   **Size:** Unlike most other testicular tumours, it generally does not cause massive testicular enlargement. It is often detected merely as a small palpable nodule.
*   **Appearance:** The tumour is characteristically soft, fleshy, and extremely prone to extensive [[haemorrhage]] and [[Tissue Necrosis|necrosis]].
*   **"Burned-Out" Primary:** The primary tumour may completely outgrow its blood supply, undergo extensive ischaemic necrosis, and be entirely replaced by a fibrous scar. In such cases, the patient may present with massive, widespread metastases while the primary testicular lesion is clinically occult. 

#### Microscopic Morphology
> [!warning] Diagram Alert
> Microscopic view of choriocarcinoma showing biphasic population of mononucleated cytotrophoblasts and multinucleated syncytiotrophoblasts surrounded by extensive areas of haemorrhage and necrosis

The classic histological hallmark of choriocarcinoma is a biphasic proliferation of two distinct trophoblastic cell populations in the background of marked haemorrhage and necrosis:

| Cell Type | Morphological Features | Function / Marker |
| :--- | :--- | :--- |
| **Cytotrophoblasts** | Regular, polygonal cells with distinct cell borders, clear cytoplasm, and a single uniform nucleus. They grow in compact cords and masses. | Acts as the proliferative stem cell component of the tumour. |
| **Syncytiotrophoblasts** | Large, multinucleated giant cells with irregular or lobular hyperchromatic nuclei and abundant, deeply eosinophilic cytoplasm. | Responsible for the synthesis and secretion of [[human chorionic gonadotropin]] (hCG). |

*Note: The definitive diagnosis requires the presence of both cell types. There is an absolute lack of well-formed chorionic villi (a distinguishing feature from a normal placenta or [[hydatidiform mole]]).*

#### Tumour Markers
*   **hCG (Human Chorionic Gonadotropin):** Serum and urinary levels are massively elevated in 100% of cases. 
*   On [[immunohistochemistry]], the syncytiotrophoblasts stain intensely positive for hCG.
*   *Clinical Correlation:* Because the alpha subunit of hCG is structurally identical to LH, FSH, and TSH, markedly elevated hCG can cause cross-reactivity leading to gynaecomastia or[[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]].

#### Spread and Metastasis
*   **Aggressiveness:** Extremely aggressive with early and widespread haematogenous spread (predilection for blood vessels over lymphatics).
*   **Common Sites:** 
    *   Lungs (often presenting classically as multiple "cannonball metastases" on chest X-ray)
    *   Liver
    *   Brain
    *   Bones
*   Patients often present with symptoms related to secondary metastatic deposits (e.g., [[haemoptysis]], neurological deficits) rather than the primary testicular mass.

#### Prognosis and Clinical Behaviour
*   **Prognosis:** Carries a very poor prognosis compared to other [[testicular tumours]].
*   **Treatment Response:** Unlike gestational choriocarcinoma in females (which is highly responsive to chemotherapy), choriocarcinomas arising from the male germ cell pathway are highly **radioresistant** and **chemoresistant**.

#### Mnemonic for Quick Recall
**CHORIO**
*   **C** - **C**ytotrophoblasts & Syncytiotrophoblasts (biphasic cells)
*   **H** - **H**aemorrhage & Necrosis (prominent gross features)
*   **O** - **O**ccult primary (small nodule or just a fibrous scar)
*   **R** - **R**are in pure form (usually a mixed NSGCT)
*   **I** - **I**nsensitive to chemotherapy (poor prognosis)
*   **O** - **O**verproduction of hCG

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
