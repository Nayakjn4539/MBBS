---
status: pending
tags: []
subject: Physiology
topic: Adrenal Gland
up: 911
Date: 2026-10-11
Time: 16:54
video link:
---

# Cushings Syndrome

### Definition and Overview
[[Cushing syndrome]] is a pathophysiological disorder caused by prolonged, excessive exposure to [[glucocorticoids]] (primarily [[cortisol]]). This excess can arise from endogenous overproduction by the [[adrenal cortex]] or from exogenous administration. The systemic effects are profound, impacting carbohydrate, protein, and lipid metabolism, as well as the cardiovascular, immunologic, and skeletal systems.

### Etiology and Classification
The causes of Cushing syndrome are broadly divided into ACTH-dependent and ACTH-independent mechanisms. 

**Exogenous (Iatrogenic) Cause:**
*   **Prolonged Glucocorticoid Administration:** The most common overall cause of Cushing syndrome in clinical practice. 

**Endogenous Causes:**

| Classification | Underlying Pathology | Characteristics |
| :--- | :--- | :--- |
| **ACTH-dependent Cushing syndrome** | [[Pituitary adenoma]] (**Cushing disease**) | An ACTH-secreting tumor of the anterior pituitary gland. Represents the majority of endogenous cases. |
| | Ectopic ACTH syndrome | Non-pituitary tumors (frequently found in the lungs) that abnormally secrete [[Adrenocorticotropic Hormone\|ACTH]] or [[corticotropin-releasing hormone]] (CRH). |
| **ACTH-independent Cushing syndrome** | Adrenocortical tumors | Benign adrenal adenomas or malignant adrenal carcinomas that autonomously secrete excess cortisol. |
| | Abnormal Receptor Expression | Rare cases where adrenocortical cells abnormally express receptors for gastric inhibitory polypeptide (GIP), [[Antidiuretic Hormone\|vasopressin]], Î²-adrenergic agonists, [[Cytokines\|interleukin-1]] (IL-1), or [[gonadotropin-releasing hormone]] (GnRH), causing these molecules to stimulate glucocorticoid secretion. |

> [!warning] Diagram Alert
> Flowchart showing the hypothalamic-pituitary-adrenal axis and the points of dysregulation in ACTH-dependent versus ACTH-independent Cushing syndrome

### Clinical Features
The clinical manifestations of Cushing syndrome reflect the exaggerated physiological actions of cortisol and, occasionally, co-secreted [[Adrenal Hormones#Adrenal Androgens|adrenal androgens]].

#### Body Fat Redistribution
Excess cortisol alters lipid metabolism, causing lipolysis in some areas and lipogenesis in others:
*   **Centripetal obesity:** Prominent fat deposition in the trunk leading to a pendulous abdomen.
*   **Moon face:** Fat accumulation in the cheeks and face, creating a rounded, plethoric appearance.
*   **Buffalo hump:** Fat pad deposition on the upper back/cervicothoracic junction.

#### Protein Depletion and Musculoskeletal Effects
Glucocorticoids induce massive protein catabolism, leading to widespread structural weakening:
*   **Muscle wasting:** Thinning of the extremities and poor muscle development, leading to prominent muscle weakness and loss of tone.
*   **Skin changes:** Extremely thin skin and subcutaneous tissue.
*   **Purplish striae:** Fat deposition stretches the weakened, thinned skin of the abdomen, making underlying blood vessels prominent and creating wide, purple stretch marks.
*   **Easy bruisability:** Increased capillary fragility leads to frequent [[Hemorrhagic Disorders|ecchymoses]].
*   **[[Osteoporosis]]:** Increased bone reabsorption and decreased bone mineralization lead to a severe loss of bone mass. This often presents as vertebral body collapse and pathologic fractures.

#### Metabolic and Endocrine Derangements
*   **[[Diabetes Mellitus|Hyperglycemia]] and Glucose Intolerance:** Glucocorticoids exert an anti-insulin action in peripheral tissues and stimulate hepatic gluconeogenesis. Up to 20% of patients develop full-blown, insulin-resistant diabetes mellitus (often termed **Adrenal Diabetes**).
*   **Dyslipidemia:** Increased blood cholesterol and lipid levels.
*   **Androgen Excess:** Co-secretion of adrenal androgens causes [[hirsutism]] (excess facial and body hair) and acne.

#### Cardiovascular and Renal Effects
*   **[[Cardiovascular Diseases|Hypertension]]:** Caused by mineralocorticoid-like cross-reactivity and fluid retention.
*   **[[Hypokalemia]]:** Potassium depletion due to renal excretion, which further exacerbates muscle weakness.
*   **[[Edema]]:** Sodium and water retention.

#### Hematologic and Immune Changes
Excess cortisol significantly alters blood cell lineages:
*   **Increases:** â†‘ RBCs (**[[polycythemia]]**), â†‘ [[platelets]], â†‘ [[Leukocyte Classification#Neutrophils|neutrophils]].
*   **Decreases:** â†“ [[lymphocytes]], â†“ [[Neutrophil Structure and Function|eosinophils]], â†“ [[basophils]].
*   **Immunosuppression:** Leads to poor wound healing and increased susceptibility to infections. 

#### Neuropsychiatric and Other Systemic Features
*   **Psychiatric disturbances:** Can range from insomnia and euphoria to severe depression and frank psychosis.
*   **Gastrointestinal:** Increased susceptibility to [[peptic ulcers]].
*   **Hyperpigmentation:** Seen *only* in ACTH-dependent causes (ectopic tumors or Cushing disease) because high levels of ACTH and its precursor fragments stimulate melanocytes.

> [!warning] Diagram Alert
> Illustration of a patient exhibiting the classic systemic signs of Cushing syndrome, pointing to the moon face, buffalo hump, abdominal striae, thin extremities, and bruising

### Helpful Mnemonic

To remember the broad clinical presentation, use the mnemonic **CUSHING**:
*   **C** - **C**entripetal obesity / **C**holesterol elevated
*   **U** - **U**lcers (peptic) 
*   **S** - **S**triae (purple) / **S**kin thinning
*   **H** - **H**ypertension / **H**irsutism / **H**ypokalemia
*   **I** - **I**nsomnia / **I**mmunosuppression / **I**nsulin resistance
*   **N** - **N**eutrophilia / **N**eurologic (psychiatric) changes
*   **G** - **G**lucose intolerance / **G**rowth of facial hair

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
