---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 617
---

# Neoplastic Polyps

### **Definition and Overview**
A polyp is defined as any growth or mass protruding from the mucous membrane into the underlying lumen. Neoplastic polyps, frequently referred to as colorectal adenomas, are benign epithelial tumors that possess a well-defined potential for [[Human Papillomavirus - Epidermodysplasia Verruciformis#Malignant Transformation|malignant transformation]]. They represent the second most common type of colonic polyp and are predominantly located in the rectosigmoid colon. Because they are premalignant, all identified polyps are typically excised and subjected to microscopic examination.

---

### **Classification of Neoplastic Polyps**
Based on their architectural growth patterns, neoplastic polyps are classified into three major histological subtypes:
1. **Tubular adenoma** (Adenomatous polyp)
2. **Villous adenoma** (Villous papilloma)
3. **Tubulovillous adenoma** (Papillary adenoma or villoglandular adenoma)

> [!warning] Diagram Alert
> flowchart illustrating the classification of intestinal polyps, branching into non-neoplastic and neoplastic types, with a detailed breakdown of the three subtypes of adenomas

---

### **Morphology and Clinicopathological Features**

#### **1. Tubular Adenoma**
*   **Incidence:** This is the most common subtype, accounting for approximately 90% of all neoplastic polyps.
*   **Location:** Most frequently found in the rectosigmoid colon.
*   **Gross Appearance:** They are generally small, smooth-surfaced lesions that can be either pedunculated polyps (attached by a stalk) or sessile polyps (flat, broad-based).
*   **Microscopy:** Composed of branching, tubular glands lined by a dysplastic epithelium, which may or may not be mucin-secreting. They can exhibit varying degrees of cellular atypia.
*   **Malignant Potential:** Generally carries a low risk of developing into invasive carcinoma.

#### **2. Villous Adenoma**
*   **Incidence:** Less common than tubular adenomas but clinically highly significant due to a higher malignancy risk.
*   **Location:** Typically arise in the rectosigmoid colon.
*   **Gross Appearance:** These are larger, finger-like polyps that are usually sessile and exhibit a characteristic velvety or cauliflower-like surface.
*   **Microscopy:** Characterized by filiform (fern-like) extensions of the mucosa that are covered by dysplastic epithelium.
*   **Malignant Potential:** High risk of malignancy; invasive carcinoma is identified in about 40% of these lesions.

#### **3. Tubulovillous Adenoma**
*   **Overview:** Represents a structural intermediate between tubular and villous adenomas.
*   **Gross Appearance:** Can present as either sessile or pedunculated growths, typically ranging from 0.5 to 5 cm in diameter.
*   **Microscopy:** Displays a mixed architectural pattern featuring characteristic vertical villi on the surface and a deeper region predominantly showing a tubular glandular pattern.
*   **Malignant Potential:** The biological behavior and risk of progression to malignancy are intermediate between tubular and villous types.

---

### **Comparative Features of Tubular and Villous Adenomas**

| Feature | Tubular Adenoma | Villous Adenoma |
|---|---|---|
| **Frequency** | Most common (approx. 90%) | Less common |
| **Gross Appearance** | Small, smooth, usually pedunculated | Large, cauliflower-like/velvety, usually sessile |
| **Microscopic Pattern** | Branching tubular glands | Filiform (villiform) mucosal extensions |
| **Risk of Malignancy** | Low | High (~40% harbor invasive cancer) |

---

### **Risk Factors for Malignant Progression**
Benign [[adenomatous polyps]] are known precursors to [[Adenocarcinoma#Colorectal Adenocarcinoma|colorectal adenocarcinoma]] and progress through a well-documented adenoma-carcinoma sequence. The greatest risk for an adenoma to undergo malignant transformation is directly correlated with three specific criteria:
1.  **Size:** Lesions measuring greater than 2 cm in diameter.
2.  **Growth Pattern:** A sessile growth pattern (lacking a stalk).
3.  **Histology:** The presence of prominent villous histology.

> **Mnemonic:** 
> To easily recall the high-risk features for malignant progression in an adenoma, remember **"SVS"**:
> *   **S**ize (> 2 cm)
> *   **V**illous architecture
> *   **S**essile growth

---

### **Hereditary Syndromes Associated with Neoplastic Polyps**

**[[Familial Adenomatous Polyposis]] (FAP)**
*   **Genetics:** An autosomal dominant genetic disorder.
*   **Pathogenesis:** Driven by an inherited mutation localized to the APC gene (a recognized tumor suppressor gene).
*   **Clinical Presentation:** The hallmark of the disease is the development of hundreds to thousands (100s to 1000s) of adenomatous polyps carpeting the colonic mucosa.
*   **Prognosis:** The condition is highly premalignant; without prophylactic surgical intervention, the risk of developing [[colorectal carcinoma]] approaches 100%.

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
