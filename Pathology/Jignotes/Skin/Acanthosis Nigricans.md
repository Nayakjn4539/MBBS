---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 912
---

# Acanthosis Nigricans

**Definition and Clinical Presentation**
*   **Acanthosis Nigricans** is a cutaneous disorder characterized by the presence of a velvety thickening of the skin folds.
*   Clinically, it presents as thickened, hyperpigmented (darkened) plaques, most commonly in flexural areas such as the axillae, neck, and groin *(Note: Specific anatomic locations like the axillae and groin are not explicitly detailed in the provided sources and should be independently verified)*.

**Pathogenesis**
*   The primary mechanism involves the abnormal stimulation of epidermal cell proliferation.
*   In the context of associated malignancies, the hyperproliferation is driven by the production of **Epidermal growth factor** (EGF) by the underlying tumor cells.
*   *(Note: The following mechanism is not in the provided sources and should be independently verified: In benign cases, it is typically driven by hyperinsulinemia, where excess circulating insulin binds to insulin-like growth factor-1 (IGF-1) receptors on keratinocytes and fibroblasts, stimulating their growth).*

> [!warning] Diagram Alert
> Flowchart illustrating the stimulation of keratinocytes by Epidermal Growth Factor (EGF) secreted by underlying neoplasms, leading to epidermal hyperplasia and the clinical appearance of Acanthosis Nigricans

**Clinical Associations and Etiology**

**1. [[Paraneoplastic Syndrome]] (Malignant Acanthosis Nigricans)**
*   Acanthosis Nigricans is a classic example of a **paraneoplastic syndrome**—a symptom complex in patients with cancer that cannot be explained by local or distant spread of the tumor, nor by the elaboration of hormones indigenous to the tissue of origin.
*   It is most strongly associated with gastrointestinal adenocarcinomas, particularly:
    *   **Gastric carcinoma** (Cancer of the stomach).
    *   **Colon cancer**.
*   While it is a rare initial presentation of gastric carcinoma, its sudden appearance in an adult should prompt a thorough malignancy workup.
*   It may present simultaneously with the **Leser-Trélat sign** (the sudden eruptive appearance of multiple seborrheic keratoses), which is another cutaneous paraneoplastic marker closely associated with gastric carcinoma.

**2. Benign Associations *(Not in sources - Independent verification advised)***
*   *Obesity and [[Metabolic Syndrome|Insulin Resistance]]* (This is the most common cause overall).
*   *[[Type 2 Diabetes Mellitus]]*.
*   *[[Polycystic Ovarian Syndrome#Polycystic Ovarian Syndrome|Polycystic Ovarian Syndrome]] (PCOS)*.

**Comparison of Malignant vs. Benign Acanthosis Nigricans**

| Feature | Malignant Type (Supported by Sources) | Benign Type *(Not in Sources)* |
| :--- | :--- | :--- |
| **Onset** | Rapid and sudden | Gradual and insidious |
| **Pathogenesis** | Tumor secretion of Epidermal growth factor | Hyperinsulinemia activating IGF-1 receptors |
| **Associated Conditions** | Gastric carcinoma, Colon cancer | Obesity, [[Diabetes Mellitus]], Endocrine disorders |
| **Age Group** | Typically older adults | Commonly children, adolescents, and young adults |
| **Associated Signs** | May co-exist with the Leser-Trélat sign | May co-exist with metabolic syndrome features |

**Mnemonic**
To remember the specific malignancies associated with this condition from your pathology sources, remember:
**"A CAN of Gastric Cola"**
*   **A CAN** = **Acanthosis Nigricans**
*   **Gastric** = **Gastric carcinoma**
*   **Cola** = **Colon cancer**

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
