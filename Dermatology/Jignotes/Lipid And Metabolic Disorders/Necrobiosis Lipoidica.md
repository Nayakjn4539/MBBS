---
status: pending
tags: []
subject: Dermatology
topic: Lipid And Metabolic Disorders
up: 234
---

# Necrobiosis Lipoidica

### Necrobiosis Lipoidica (NL)

**Overview**
Necrobiosis lipoidica (NL), historically and frequently referred to as necrobiosis lipoidica diabeticorum (NLD) when associated with diabetes, is a chronic, granulomatous, and inflammatory dermatosis. The name "lipoidica" stems from the characteristic fat-like, waxy-yellow appearance of the atrophic plaques. 

**Clinical Features**
*   **Initial Lesions:** The condition begins as small, sharply bordered, elevated red papules that are capped by a slight scale. These lesions typically do not disappear under diascopic pressure.
*   **Mature Plaques:** The papules slowly evolve and coalesce into irregularly round or oval, indurated annular plaques with well-defined borders.
*   **Color and Texture:**
    *   **Center:** Becomes atrophic, depressed, and develops a characteristic sulfur-yellow or waxy-yellow hue.
    *   **Border:** Retains an active violet-red or pinkish periphery.
    *   **Surface:** Exhibits a smooth, glistening, and glazed appearance.
*   **Vascular Changes:** The thinned central skin reveals prominent telangiectasias and ectatic [[blood vessels]]. 
*   **Sites of Predilection:** Symmetrically distributed on the anterior aspect of the lower legs (shins).
*   **Complications:**
    *   **Ulceration:** Occurs in approximately one-third of patients, often precipitated by minor trauma to the atrophic skin.
    *   **Malignant Transformation:** [[Squamous cell carcinoma]] may rarely arise within chronic, non-healing ulcers. 

> [!warning] Diagram Alert
> Clinical photograph of the anterior shins demonstrating well-demarcated, yellowish-brown atrophic plaques with a raised violaceous border and visible surface telangiectasias

**Histopathology**
*   **Epidermis:** Thinned and atrophic with a notable loss of the normal rete ridge pattern.
*   **Dermis:** The hallmark feature is necrobiosis—foci of structural damage where collagen becomes "blurred," deeply eosinophilic, and degenerated. 
*   **Inflammatory Infiltrate:** The necrobiotic zones are surrounded by a palisading granulomatous infiltrate consisting of [[lymphocytes]], histiocytes, and multinucleated giant cells. 

**Associations**
*   **[[Diabetes Mellitus]]:** There is a highly recognized association with diabetes, although NL can present in non-diabetic individuals. Meticulous control of blood sugar is fundamental to management, though glycemic control alone does not reliably clear the skin lesions.

**Management and Treatment**

| Treatment Category | Specific Modalities | Clinical Pearls |
| :--- | :--- | :--- |
| **Topical & Intralesional** | Superpotent [[Corticosteroids\|topical corticosteroids]] (with occlusion)<br>Topical calcineurin inhibitors<br>Intralesional triamcinolone | Intralesional injections must be placed strictly into the inflammatory papules and active advancing edges. **Never inject the yellow center**, as this induces ulceration. |
| **Rheologic Agents** | Pentoxifylline<br>Low-dose aspirin<br>[[Dipyridamole]]<br>Nicotinamide | Theoretically aimed at improving microcirculation, although studies often reveal normal blood flow in NLD lesions. |
| **Oral Immunomodulators** | Antimalarials<br>[[Thalidomide]] | Preferred non-immunosuppressive options that do not interfere with blood sugar control. |
| **Systemic Immunosuppressants** | Systemic [[Topical and Systemic Corticosteroids\|corticosteroids]]<br>[[Mycophenolate mofetil]]<br>Cyclosporin A | Reserved for severe, refractory cases unresponsive to topical therapies. |
| **Biologics** | [[Immunosuppressants\|TNF inhibitors]] ([[infliximab]], [[etanercept]]) | Can be administered systemically or via intralesional injection. *Paradox:* Patients on TNF inhibitors for other conditions have occasionally developed de novo NL. |
| **Physical & Surgical Therapies** | [[Psoriasis\|PUVA]]<br>UVA1 phototherapy<br>Photodynamic therapy<br>Hyperbaric oxygen therapy<br>Surgical excision and skin grafting | Photodynamic therapy is effective in about 33% of patients. Hyperbaric oxygen helps heal chronic ulcers. Surgery is a last resort due to a high rate of recurrence at the graft margins. |
| **Metabolic Agents** | Pioglitazone | May be beneficial in select patients, aiding in both metabolic and dermatologic control. |

**Mnemonic to Remember Necrobiosis Lipoidica:**
**NLD**
*   **N** - **N**ecrobiosis on histology / **N**odules and papules initially
*   **L** - **L**egs (anterior shins) / **L**ipoidica (waxy, sulfur-yellow atrophic center)
*   **D** - **D**iabetes association / **D**ilated vessels (telangiectasias)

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
