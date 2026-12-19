---
status: pending
tags: []
subject: Physiology
topic: Pituitary
up: 863
---
# Gigantism

**Definition:** 
Gigantism is an endocrine disorder characterized by the hypersecretion of [[Growth Hormone]] (GH) during childhood, specifically occurring before the fusion of the epiphyses with the shafts of long bones. 

**Etiology:**
*   The most common cause is a [[pituitary adenoma]] (a tumor of the somatotrophs located in the anterior pituitary gland).
*   In rare instances, it can be caused by extra-pituitary lesions, such as tumors causing increased hypothalamic secretion of [[Growth Hormone-Releasing Hormone]] (GHRH).

**Pathophysiology:**
*   Excessive Growth Hormone leads to the increased production of Insulin-like Growth Factor-1 (IGF-I) or somatomedins, synthesized primarily by the liver.
*   Because the epiphyseal plates are still open in childhood, the excess GH and IGF-I stimulate extreme linear bone growth, resulting in extraordinary height.
*   If the hypersecretion of GH continues into adulthood after epiphyseal fusion, the patient develops features of[[Acromegaly]]] alongside their tall stature, a condition termed Acromegalic gigantism.

**Clinical Features:**
*   **Skeletal and Growth:** Extraordinary linear height and rapid growth spurts.
*   **Organ Effects:** Abnormal growth of internal organs known as visceromegaly (including cardiomegaly, [[Chronic Liver Disease|hepatomegaly]], and splenomegaly), which can progressively impair function and prove fatal if left untreated.
*   **Metabolic:** [[Diabetes Mellitus|Hyperglycemia]] and glucose intolerance due to the diabetogenic effect of GH, which significantly decreases insulin sensitivity.
*   **Neurological/Mass Effects:** As the pituitary tumor enlarges, it expands the sella turcica and can compress the optic chiasma, resulting in severe headaches and bitemporal hemianopia (loss of outer visual fields).
*   **Associated Endocrine Abnormalities:** [[Pituitary Gland#Pituitary Adenomas|Pituitary adenomas]] involving somatotrophs often co-secrete [[prolactin]] (in 20-40% of patients), which can lead to inappropriate lactation and [[gynecomastia]]. Additionally, expansion of a large mass can compress normal pituitary tissue, potentially leading to panhypopituitarism.

**Diagnosis:**
*   Demonstration of abnormally high plasma levels of Growth Hormone and IGF-I.
*   Imaging studies, such as a [[Computed Tomographyscan|CT scan]] or [[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]] of the brain, are used to clearly identify and localize the pituitary tumor.

**Treatment:**
*   **Surgical:** The definitive and best option to cure the disease is the surgical removal of the pituitary tumor.
*   **Medical:** Administration of [[Somatostatin]] analogs to physiologically inhibit GH release.

> [!warning] Diagram Alert
> Flowchart demonstrating the pathophysiology of Growth Hormone excess before versus after epiphyseal plate closure leading to Gigantism and Acromegaly respectively

### Comparison Table: Gigantism vs. Acromegaly

| Feature | Gigantism | Acromegaly |
| :--- | :--- | :--- |
| **Onset** | Childhood / before puberty | Adulthood (usually 30-50 years) |
| **Epiphyseal Status** | Open (before fusion) | Closed (after fusion) |
| **Primary Bone Effect** | Extreme linear growth in length | Overgrowth of membranous bones resulting in broadening |
| **Key Physical Signs** | Extraordinary tall stature | Prognathism, coarse facial features, increased heel pad thickness, broadening of hands/feet |

**Mnemonic for Gigantism features:**
**GIANT**
**G**rowth Hormone excess
**I**nsulin resistance leading to Hyperglycemia
**A**denoma of somatotrophs
**N**erve compression (compressing the Optic chiasma resulting in bitemporal hemianopia)
**T**all stature because of open epiphyses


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
