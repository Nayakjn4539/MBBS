---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 984
---

# Liposarcoma

### Definition and Histogenesis
Liposarcoma is one of the most common soft tissue sarcomas in adults, ranking next in frequency only to malignant fibrous histiocytoma. Unlike a benign [[lipoma]], which originates from mature adipose cells, a liposarcoma arises from primitive mesenchymal cells specifically known as lipoblasts.

### Epidemiology and Clinical Features
*   **Age of Onset:** The peak incidence occurs in the **5th to 7th decades of life**.
*   **Location:** In stark contrast to lipomas (which are generally subcutaneous), liposarcomas frequently occur in **deep tissues**.
    *   The most frequent sites include the intermuscular regions of the thigh, the buttocks, and the retroperitoneum.

> [!warning] Diagram Alert
> A visual map of the human body highlighting the deep tissues of the thigh, buttocks, and retroperitoneum as the primary sites for liposarcoma

### Gross Pathology
*   **Size and Appearance:** Presents as a nodular mass, usually measuring **5 cm or more** in diameter. Retroperitoneal masses are known to grow to massive proportions before clinical detection.
*   **Tumour Borders:** The tumour is generally circumscribed macroscopically but is highly infiltrative into surrounding normal tissues.
*   **Cut Section:** The cut surface typically appears grey-white to yellow, with a characteristic myxoid and gelatinous consistency.

### Microscopic Pathology (Histopathology)
The absolute **hallmark of diagnosis** for liposarcoma is the microscopic identification of a variable number of **lipoblasts**. These cells contain characteristic lipid vacuoles in their cytoplasm. The vacuoles represent fat and can be either univacuolated or multivacuolated, often indenting or scalloping the atypical nucleus.

#### Major Histological Subtypes
There are four major histological variants of liposarcoma, exhibiting differing degrees of differentiation and aggressiveness:

| Histological Subtype | Distinguishing Microscopic Features | Clinical & Diagnostic Notes |
| :--- | :--- | :--- |
| **Well-differentiated liposarcoma** | Closely resembles a benign lipoma but is distinguished by the presence of uni- or multi-vacuolated lipoblasts. | Least aggressive subtype; locally recurrent but low metastatic potential. |
| **Myxoid liposarcoma** | **Most common histologic type.** Composed of monomorphic, fusiform, or stellate cells representing primitive mesenchymal cells dispersed in a mucopolysaccharide-rich ground substance. | Conspicuous hallmark: **Chicken-wire pattern** formed by a prominent meshwork of branching capillaries. Occasional tumour giant cells are present. |
| **Round cell liposarcoma** | Composed of uniform, round to oval cells with fine multivacuolated cytoplasm and central hyperchromatic nuclei. | Can morphologically mimic a signet-ring carcinoma. Differentiated by negative mucin stains. |
| **Pleomorphic liposarcoma** | Highly undifferentiated and the most anaplastic type. Displays numerous large tumour giant cells and bizarre, monstrous lipoblasts. | Most aggressive subtype with a very poor prognosis. |

> **Mnemonic to remember Liposarcoma Subtypes:**
> **W**hy **M**y **R**etroperitoneum **P**ains?
> *   **W**ell-differentiated
> *   **M**yxoid
> *   **R**ound cell
> *   **P**leomorphic

> [!warning] Diagram Alert
> Microscopic illustrations comparing the four histological subtypes, specifically highlighting the scalloped nucleus of a multivacuolated lipoblast and the classic chicken-wire capillary network of the myxoid variant

### Key Diagnostic Pearls
*   **Lipoblast Identification:** Recognizing the lipoblast is the cornerstone of diagnosis. Look for the lipid-filled vacuoles pushing against the hyperchromatic nucleus.
*   **Differential Diagnosis in Round Cell Type:** The round cell liposarcoma can easily be confused with a metastatic signet-ring carcinoma (such as from the stomach). 
    *   *Pathology Tip:* A true signet-ring cell contains intracellular mucin, whereas a lipoblast contains lipid. Utilizing a mucin stain (which will be negative in liposarcoma) cleanly differentiates the two entities.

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
