---
status: pending
tags: []
subject: Dermatology
topic: Genodermatoses
up: 249
---

# Rothmund-Thomson Syndrome

**Rothmund-Thomson syndrome (RTS)** is a rare, inherited genodermatosis characterized by distinct skin changes, photosensitivity, and an array of severe systemic and neoplastic complications.

#### Etiology and Genetics
*   **Genetic Mutation:** The syndrome is predominantly associated with biallelic mutations in the **RECQL4 gene**.
*   **Molecular Mechanism:** The RECQL4 gene encodes for a protein responsible for **DNA helicase activity**. A defect in this enzyme leads to impaired DNA repair and profound genomic instability.
*   **Related Conditions:** Abnormal DNA helicase activity is also the underlying mechanism in other chromosomal instability syndromes, namely **Werner syndrome** and **Bloom syndrome**.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis from RECQL4 gene mutation to dna helicase dysfunction and resulting multisystem clinical manifestations

#### Clinical Manifestations

##### 1. Cutaneous Findings (Skin Lesions)
The cutaneous disease progresses sequentially through two distinct phases:
*   **Acute Phase:**
    *   Presents as tense, pink, **edematous patches**.
    *   **Distribution:** Primarily affects the cheeks, hands, feet, and buttocks.
    *   **Sparing:** The chest, back, and abdomen are characteristically spared.
    *   **Photosensitivity:** Brief sun exposure can trigger severe local reactions, including the formation of **bullae** or intense **erythema**.
*   **Chronic Phase:**
    *   Characterized by the development of **poikiloderma**, which classically consists of a triad of:
        1.  Fine, reticulated, or punctate **cutaneous atrophy**.
        2.  **Telangiectasia**.
        3.  **Reticulated pigmentation**.
    *   **Distribution:** Heavily affects the arms and legs, but distinctly **spares** the antecubital fossae and popliteal fossae.

##### 2. Extracutaneous Findings (Systemic Involvement)
*   **Musculoskeletal System:**
    *   **[[Short stature]]** (present in approximately 66% of patients).
    *   Small hands featuring **radial ray defects**.
    *   **[[Congenital Syphilis|Saddle nose]]** deformity.
    *   Numerous other generalized **bone defects** (present in ~75% of cases).
*   **Hair, Nails, and Teeth:**
    *   **Hair:** Absence or sparseness of eyebrows and eyelashes (73%); **[[Alopecia Areata|alopecia]]** of the scalp (50%).
    *   **Nails:** **Dystrophic nails** (25–60%).
    *   **Teeth:** **Defective dentition** (25–60%).
*   **Ophthalmologic:** Development of **cataracts**, which typically appear in childhood or young adulthood.
*   **Other Organ Systems:** Can include **[[Erectile Dysfunction|hypogonadism]]** and **[[glomerulonephritis]]**.

#### Associated Neoplasms (Malignancy Risk)
Patients with Rothmund-Thomson syndrome have a markedly heightened predisposition to both cutaneous and noncutaneous malignancies:

| Tumor Category | Associated Neoplasms |
| :--- | :--- |
| **Cutaneous Malignancies** | **[[Squamous cell carcinoma]]** (SCC), **Bowen's disease**, **[[basal cell carcinoma]]** (BCC), and **[[melanoma]]**. |
| **Noncutaneous Malignancies** | **[[Osteosarcoma]]** (The risk for this specific primary bone tumor is exceptionally high, occurring in >30% of patients). |

#### Mnemonic
To easily remember the key exam-tested features of **ROTHMUND**, use this mnemonic:
*   **R** - **Radial ray defects** & **RECQL4 gene** mutation
*   **O** - **Osteosarcoma** risk is exceptionally high (>30%)
*   **T** - **Teeth defects** & **Telangiectasia**
*   **H** - **Hair loss** (alopecia, absent eyelashes/eyebrows)
*   **M** - Mutation causing lack of **DNA helicase activity**
*   **U** - **UV sensitivity** (photosensitivity causing bullae/erythema)
*   **N** - **[[Nail]]** (dystrophic) & **Nose** (**saddle nose**)
*   **D** - **Dermatosis** progressing to **poikiloderma**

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
