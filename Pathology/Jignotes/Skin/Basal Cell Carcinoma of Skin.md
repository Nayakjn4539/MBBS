---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 918
---

# Basal Cell Carcinoma of Skin

### **Basal Cell Carcinoma (BCC) of the Skin**

[[Basal cell carcinoma]] (BCC) is the most common invasive cancer in humans, constituting approximately 80% of all non-melanoma skin cancers. It is a locally aggressive, slow-growing tumor that arises from the basal layer of the [[epidermis]].

---

#### **Etiology and Risk Factors**
The development of BCC is closely linked to environmental and genetic factors:
*   **[[Radiation Carcinogenesis|Ultraviolet (UV) radiation]]:** Prolonged exposure to strong sunlight is the primary risk factor, leading to UVB-induced DNA damage. 
*   **Complexion:** Higher incidence in fair-skinned individuals (e.g., Europeans, inhabitants of Australia and New Zealand) who lack protective [[melanin]].
*   **Genetic Disorders:** 
    *   [[Xeroderma pigmentosum]] (defective DNA repair).
    *   [[Albinism]].
    *   Gorlin syndrome (Nevoid basal cell carcinoma syndrome), associated with mutations in the PTCH gene.
*   **Other Factors:** [[Immunosuppressive therapy]], arsenic exposure, and chronic [[inflammation]] (e.g., burn scars, draining sinus tracts).

---

#### **Clinical Features and Gross Morphology**
BCC is typically a slow-growing and locally invasive neoplasm that rarely metastasizes.
*   **Location:** Occurs almost exclusively on hairy skin. Approximately 90% of cases are located on the face, usually above a line drawn from the earlobe to the corner of the mouth (e.g., inner aspect of the nose, around the orbit, upper lip).
*   **Classic Appearance:** It commonly presents as an insidious, painless, non-healing ulcer or an elevated "pink, pearl-like papule". 
*   **Vascularity:** The central crater is often surrounded by dilated (telangiectatic) [[blood vessels]].
*   **Rodent Ulcer:** Advanced lesions may ulcerate and progressively invade underlying structures, including bone and facial sinuses, destroying tissue like a rodent gnawing, earning it the name rodent ulcer.

**Clinical Subtypes of BCC:**

| Subtype | Incidence | Key Characteristics |
| :--- | :--- | :--- |
| **Nodular / Noduloulcerative** | >60% | Well-circumscribed, dome-shaped, pearly nodule with or without central ulceration. |
| **Superficial** | Common on extremities | Presents as a red scaly patch resembling chronic [[Atopic Dermatitis\|dermatitis]]. Spreads superficially over a large surface area. |
| **Morphea (Sclerosing)** | ~10% | Flat or slightly depressed, fibrotic, and firm lesion. Deeply infiltrative character extending beyond clinically obvious margins. |

---

#### **Histopathology (Microscopy)**

> [!warning] Diagram Alert
> Microscopic illustration of Basal Cell Carcinoma showing nests of basaloid cells with peripheral palisading and a clear retraction cleft between the tumor and surrounding stroma.

The diagnosis of BCC relies heavily on distinctive microscopic hallmarks:
1.  **Basaloid cells:** The tumor is composed of irregular masses or nests of proliferating cells that resemble the basal layer of the epidermis. These are small blue cells with hyperchromatic nuclei and scanty [[cytoplasm]].
2.  **Peripheral palisading:** A highly characteristic feature where the outermost row of dark-staining tumor cells within the nests align in a parallel, fence-like arrangement.
3.  **Retraction artifact (Clefting):** There is a characteristic separation artifact (cleft) between the tumor cell nests and the surrounding stroma, typically occurring during tissue processing.
4.  **Stromal Changes:** The surrounding connective tissue stroma shows varying amounts of collagen deposition and abundant mucin. 
5.  **Growth Patterns:** While the solid pattern is most common, the tumor can exhibit various patterns including masses of pigmented cells, strands (morphea pattern), keratotic masses, adenoid patterns, and cystic changes.

---

#### **Prognosis and Treatment**
*   **Behavior:** BCC is locally destructive but metastasis is extremely rare.
*   **Treatment:** Surgical excision is the primary and typically curative treatment.

---

**Mnemonic for Basal Cell Carcinoma:**
**"BCC"**
*   **B**asaloid cells with **B**order palisading
*   **C**rater (central ulceration) with **C**lefting (retraction artifact)
*   **C**hronic sun exposure (UVB) / **C**hromosome 9 (**PTCH** gene)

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
