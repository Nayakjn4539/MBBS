---
status: pending
tags: []
subject: Pathology
topic: Pancreas
up: 670
---

# Pancreatic Carcinoma

Pancreatic Carcinoma is a highly malignant neoplasm of the pancreas. While the term generally refers to cancers of the exocrine pancreas (which constitute the vast majority), tumors can also arise from the endocrine components. 

### Classification of Pancreatic Tumors
1. **Ductal tumors** (approx. 90%)
2. **Islet cell tumors** / **Endocrine tumors** (approx. 5%)
3. **Acinar tumors** (approx. 2%)
4. **Others** (rare)

---

## 1. Exocrine Pancreatic Carcinoma (Infiltrating Ductal Carcinoma)
The most common form of visceral malignancy in the pancreas, typically affecting adults over the age of 50. 

### Aetiopathogenesis and Risk Factors
*   **Smoking**: A major environmental risk factor.
*   **[[Chronic pancreatitis]]**: Long-standing inflammation increases the risk.
*   **Genetics**: Almost all cases show a combination of mutations in the **K-RAS gene** and **CDKN2A gene**. 
*   *Note: Excessive consumption of alcohol/coffee and [[cholelithiasis]] are NOT considered direct risk factors for pancreatic cancer.*

> [!warning] Diagram Alert
> outline of the pancreas showing the head, body, and tail with percentage distribution of carcinomas and compression of the common bile duct

### Morphological Features

**Gross Pathology**
The location of the tumor dictates its gross appearance and clinical presentation:
*   **Head of pancreas (70%)**: Presents as a small, homogeneous, poorly-defined, grey-white mass. There is no sharp demarcation from the surrounding normal parenchyma. It readily extends into the ampulla of Vater, common bile duct, and [[Parts of GI System|duodenum]]. 
*   **Body of pancreas and Tail of pancreas (30%)**: Present as large, irregular masses. Due to the lack of early obstructive symptoms, they grow silently and frequently infiltrate adjacent organs like the transverse colon, stomach, liver, [[spleen]], and regional lymph nodes.

**Microscopic Pathology**
*   Arises from the ductal epithelium.
*   Typically presents as a **Well-differentiated adenocarcinoma**. It can be mucinous or non-mucin secreting.
*   **Perineural invasion**: Highly common feature and diagnostic of malignancy.
*   **Lymphatic metastasis** and **Blood-borne metastasis** are very frequent. 
*   *Other rare variants*: Adenoacanthoma (glandular carcinoma with benign squamous elements), Tumor giant cell formation (marked anaplasia and pleomorphism), and [[Acinar cell carcinoma]].

### Clinical Features
Symptoms heavily depend on the site of origin:
1.  **[[Post-Hepatic Jaundice|Obstructive jaundice]]**: Most common and early feature of head carcinomas. Characterized by dark urine, clay-like stools, intense pruritus, and elevated serum alkaline phosphatase. Frequently accompanied by a palpable, non-tender gallbladder (**Courvoisier sign**).
2.  **Abdominal pain**: Radiating to the back.
3.  **Constitutional symptoms**: Anorexia, extreme weight loss, cachexia, and weakness.
4.  **Secondary diabetes mellitus**: Typically associated with tumors arising in the body or tail of the pancreas.
5.  **Migratory thrombophlebitis / Trousseau's syndrome**: Seen in ~10% of patients. Presents as swelling, erythema, and tenderness in extremities due to tumor-induced hypercoagulability.

> **Mnemonic for Pancreatic Cancer presentation: "PAIN"**
> **P** - Pruritus & Pale stools (Obstructive Jaundice)
> **A** - Anorexia / Weight loss
> **I** - Intermittent thrombophlebitis (Trousseau's)
> **N** - New-onset Diabetes (if in body/tail)

### Laboratory Diagnosis & Prognosis
*   **[[Mucinous tumours of ovary#Tumor Markers|Tumor Markers]]**: Markedly increased levels of **CA 19-9** and **Carcinoembryonic antigen** (**CEA**).
*   **Prognosis**: Extremely poor. The 1-year survival rate is very low, and only ~10% of patients survive 2 years. 
*   **Treatment**: Surgical resection involving en bloc removal of the pancreatic head, neck, proximal duodenum, and gallbladder (**Whipple procedure**).

---

## 2. Endocrine Pancreatic Tumors (Islet Cell Tumors)
Islet cell tumors are rare neoplasms (<5% of pancreatic tumors) arising from the [[islets of Langerhans]]. They can be benign or malignant and are often associated with the **[[Multiple Endocrine Neoplasia type 1]]** (**MEN 1**) syndrome.

### General Morphology
*   Composed of cords and nests of uniform cells with round nuclei and moderate cytoplasm. 
*   Benign tumors may show "endocrine atypia", so metastasis is the only definitive sign of malignancy.

### Clinical Types & Syndromes

| Tumor Type | Cell of Origin | Secretory Product | Associated Clinical Syndrome / Features |
| :--- | :--- | :--- | :--- |
| **[[Insulinoma]]** | [[Beta cells]] | [[Insulin]] | Most common. Usually benign. Presents with episodic **[[Hypoglycemia in neonate\|hypoglycemia]]**, altered mental status (relieved by glucose administration). Labs show elevated insulin and **[[C-peptide]]**. |
| **Gastrinoma** | G-cells | [[Gastrin]] | Causes **[[Zollinger-Ellison syndrome]]**: fulminant, treatment-resistant, multiple [[peptic ulcers]] extending into the jejunum. Gastric acid hypersecretion. |
| **Glucagonoma** | [[Alpha cells]] | [[Glucagon]] | Presents with mild diabetes mellitus, anemia, and a characteristic skin rash (**necrolytic migratory erythema**). |
| **[[Neuroendocrine Neoplasms#Somatostatinoma\|Somatostatinoma]]** | D-cells | [[Somatostatin]] | Presents with **achlorhydria** (due to inhibition of gastrin), **cholelithiasis** (due to inhibition of CCK), and steatorrhea. |
| **VIPoma** | D1 cells | [[Vasoactive Intestinal Peptide]] | Produces **WDHA syndrome**: Watery Diarrhea, Hypokalemia, and Achlorhydria. |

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
