---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 869
---


# Thyroid Adenomas (Follicular Adenomas)

### Definition and Basic Concepts
A thyroid adenoma (most commonly referred to as a **follicular adenoma**) is a true, benign, neoplastic proliferation of the follicular epithelium of the [[thyroid gland]]. It is the most common benign thyroid neoplasm and usually presents as a distinct, painless, solitary nodule. 

### Clinical Features and Functional Status
Most thyroid adenomas are asymptomatic and are discovered incidentally. Based on their functional status and radioactive iodine uptake (RAIU), they are classified into two clinical types:

*   **Nonfunctional Adenomas (Cold Nodules):** 
    *   Constitute the vast majority of cases.
    *   They take up less iodine than normal thyroid tissue and therefore appear as "cold nodules" on a radionuclide scan.
*   **Functional Adenomas (Hot Nodules / Toxic Adenomas):**
    *   These tumours autonomously secrete [[thyroid hormones]] independently of [[thyroid-stimulating hormone]] (TSH) stimulation.
    *   Take up increased amounts of radioactive iodine and appear as "hot nodules".
    *   May produce mild [[Pathology/Jignotes/Endocrine System/Hyperthyroidism]] (toxic adenoma) resulting in clinical symptoms like palpitations, weight loss, and tremors.

### Pathogenesis of Toxic Adenomas
Functional adenomas exhibit **thyroid autonomy**. This typically results from acquired genetic mutations in the TSH receptor signaling pathways.
1. Mutation occurs in the receptor or G-proteins.
2. Leads to **↑ Intracellular levels of [[cyclic AMP]]**.
3. Causes **↑ Proliferation of thyroid epithelium**.
4. Results in **↑ Production of thyroid hormones** independently of physiologic feedback.
5. Clonal expansion eventually forms a toxic adenoma.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of toxic thyroid adenomas showing the progression from genetic mutation to cyclic AMP elevation, cellular proliferation, and ultimate adenoma formation

### Gross Morphology
*   **Appearance:** Typically a solitary, spherical, and distinctly **encapsulated lesion**.
*   **Size:** Varies widely, usually ranging from 1 to 10 cm in diameter.
*   **Cut Surface:** Grey-white to red-brown and sometimes gelatinous depending on the amount of colloid. 
*   **Surrounding Tissue:** The adenoma prominently bulges above the surface when cut and sharply **compresses the adjacent normal thyroid parenchyma**.
*   **Regressive Changes:** Due to their growth, they often outstrip their blood supply, leading to secondary degenerative changes:
    *   Foci of haemorrhage
    *   Fibrosis and scarring
    *   Dystrophic calcification
    *   Cystic degeneration

### Microscopic Features
The absolute defining hallmark of a follicular adenoma is the presence of an intact, well-defined fibrous capsule that entirely surrounds the tumour. The cells do *not* invade the capsule or the blood vessels. Based on the degree of cellularity, follicle size, and the amount of colloid, they are subclassified into several histological variants:

1.  **Macrofollicular (Colloid) Adenoma:** Large follicles distended with abundant colloid.
2.  **Microfollicular (Fetal) Adenoma:** Small, closely packed follicles lined by cuboidal cells with very little or no colloid, separated by a loose stroma.
3.  **Embryonal (Trabecular) Adenoma:** Solid cords or trabeculae of cells without distinct follicle formation.
4.  **Hürthle Cell (Oxyphil/Oncocytic) Adenoma:** Composed of large cells with abundant, granular, highly eosinophilic cytoplasm (due to packed mitochondria). 
5.  **Atypical Follicular Adenoma:** Shows significant endocrine atypia (nuclear pleomorphism, hyperchromasia, increased mitoses). *Crucially*, despite the alarming cellular appearance, it lacks capsular or vascular invasion.
6.  **Signet-ring / Clear Cell Adenoma:** Rare variants with distinctly clear cytoplasm.

### Diagnostic Challenges: The Role of FNAC
Fine needle aspiration cytology (FNAC) is heavily utilized in evaluating thyroid nodules, but it has a major limitation when it comes to follicular neoplasms:
*   **FNAC only evaluates isolated cells.** It cannot evaluate the architecture of the tumor capsule.
*   The definitive distinction between a benign follicular adenoma and a malignant [[follicular carcinoma]] depends *entirely* on the histological demonstration of **capsular invasion** or **vascular invasion**.
*   Therefore, FNAC cannot confidently distinguish between an adenoma and a carcinoma; the diagnosis requires excision and thorough microscopic examination of the entire tumor capsule.

### Differential Diagnosis

#### Follicular Adenoma vs. Adenomatous Nodule (of Multinodular Goitre)
A solitary dominant nodule in a multinodular goitre can clinically mimic an adenoma.

| Feature | Follicular Adenoma | Adenomatous Nodule |
| :--- | :--- | :--- |
| **Number of nodules** | Solitary | Usually multiple |
| **Encapsulation** | Complete, thick, well-defined capsule | Poorly encapsulated / incomplete capsule |
| **Follicle Size** | Uniform within the tumour | Highly variable |
| **Adjacent Thyroid Tissue** | Compressed; morphologically distinct from the tumour | Not compressed; similar morphology to the nodule |

#### Follicular Adenoma vs. Follicular Carcinoma
| Feature | Follicular Adenoma | Follicular Carcinoma |
| :--- | :--- | :--- |
| **Capsule** | Intact, no penetration | Tumour cells breach the full thickness of the capsule |
| **Blood Vessels** | Intact, no tumour emboli | Tumour cells found invading capsular/extracapsular vessels |
| **Metastasis** | Never | Frequently metastasises via haematogenous route |

---

### Mnemonics

To remember the key characteristics of a **Follicular Adenoma**, remember the word **SECURE**:
*   **S** - **S**olitary nodule
*   **E** - **E**ncapsulated completely
*   **C** - **C**old nodule (majority of cases on RAIU scan)
*   **U** - **U**niform follicles inside the mass
*   **R** - **R**egressive changes common (haemorrhage, cystic change)
*   **E** - **E**xclusion of capsular/vascular invasion is mandatory!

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
