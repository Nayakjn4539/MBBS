---
status: pending
tags: []
subject: Dermatology
topic: Acneiform Disorders
up: 195
---

# Rhinophyma

Rhinophyma is an advanced and severe clinical manifestation of [[rosacea]], specifically occurring in the hyperglandular subtype of the disease. It is characterized by a disfiguring, bulbous enlargement of the nose resulting from the massive hypertrophy of [[sebaceous glands]] and connective tissue. 

#### **Epidemiology and Risk Factors**
*   **Gender:** It occurs almost exclusively in men.
*   **Skin Type:** It predominates in individuals with thick, highly sebaceous skin.
*   **Disease Progression:** It represents the end-stage of the glandular type of rosacea, which may be preceded by a history of adolescent [[acne vulgaris]].

#### **Clinical Features**
*   **Morphology:** Patients present with large, hypertrophic, hyperemic nodular masses that are classically centered over the distal half of the nose.
*   **Follicular Changes:** The affected skin exhibits patulous (hugely dilated) follicular openings. These dilated follicles contain long, vermicular plugs composed of sebum and [[Keratinocytes|keratin]].
*   **Extra-nasal Involvement:** While primarily affecting the nose, similar soft tissue overgrowth can rarely affect the chin, ears, or forehead.

> [!warning] Diagram Alert
> clinical appearance of a patient with rhinophyma demonstrating bulbous enlargement of the distal nose with hyperemic nodular masses and prominent patulous follicular openings

#### **Histopathology**
Microscopic examination of a rhinophyma lesion reveals the following characteristic features:
*   Marked pilosebaceous gland hyperplasia.
*   Hypertrophy of the dermal connective tissue.
*   Dermal [[fibrosis]] accompanied by significant [[inflammation]].
*   Prominent telangiectasia (dilated blood vessels).

#### **Differential Diagnosis**
The hypertrophic tissue of rhinophyma can sometimes obscure or mimic malignant processes. It must be carefully distinguished from:
*   **Basal cell skin cancer** (or [[basal cell carcinoma]]).
*   **Cutaneous B-cell lymphoma**.

| Condition | Distinguishing Features |
| :--- | :--- |
| **Rhinophyma** | Diffuse, bulbous enlargement, patulous follicles, vermicular sebum plugs, background of rosacea. |
| **Basal cell carcinoma** | Often presents as a distinct, pearly nodule with arborizing vessels or an ulcerated plaque; may arise *within* or adjacent to rhinophymatous tissue. |
| **Cutaneous B-cell lymphoma** | Presents as firm, smooth, violaceous or erythematous nodules/tumors; lacks the characteristic severe sebaceous hyperplasia. |

#### **Management and Treatment**
The treatment of rhinophyma depends on the stage and severity of the soft tissue overgrowth. 

**Medical Management (Early Stages)**
*   **Isotretinoin:** In the early stages of the disease, oral isotretinoin is utilized. A dosage of 0.5 mg/kg/day for 20 weeks has been shown to improve rhinophyma and is particularly useful for refractory papulopustular rosacea.

**Surgical Intervention (Late Stages)**
For advanced, hypertrophic disease, medical therapy is insufficient, and surgical reshaping of the nose is required. A combination of the following approaches is often used to obtain the best esthetic result:
1.  **Heated scalpel** excision.
2.  **Electrocautery** and **radiofrequency electrosurgery** (electrosection).
3.  **Dermabrasion**.
4.  **[[Laser ablation]]:** Utilizing a CO2 laser to vaporize and sculpt the hypertrophic tissue.
5.  **Tangential excision:** Combined with scissors sculpting to reshape the nasal contour.

> **Mnemonic for Rhinophyma:**
> **NOSE**
> **N**odular masses and hyperemic growth
> **O**il glands (sebaceous glands) are massively hyperplastic
> **S**urgical ablation/sculpting is the definitive treatment
> **E**xclusive mostly to men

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
