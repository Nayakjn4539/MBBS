---
status: pending
tags: []
subject: Pathology
topic: Pancreas
up: 669
---

# Cystic Neoplasms

*(Note: The provided sources contain limited details on this specific topic, mentioning only the broad classification of true pancreatic tumours, pseudocysts, and congenital cysts. To ensure this note is comprehensive and exam-ready for a pathology student, it has been supplemented with standard pathological knowledge from outside the given sources, which you should independently verify.)*

### CYSTIC LESIONS OF THE PANCREAS: OVERVIEW

Tumour-like masses and true neoplasms of the [[exocrine pancreas]] frequently present as cystic lesions. They are broadly divided into non-neoplastic conditions (tumour-like masses) and true cystic neoplasms. True pancreatic tumours are morphologically classified into benign entities (e.g., serous cystadenoma, fibroma, [[lipoma]], and adenoma) and malignant tumours (e.g., carcinoma of the pancreas). 

> [!warning] Diagram Alert
> Flowchart classifying pancreatic cystic lesions into non-neoplastic cysts (pseudocysts, congenital cysts) and true cystic neoplasms (serous, mucinous, intraductal, and solid pseudopapillary)

---

### NON-NEOPLASTIC CYSTS (TUMOUR-LIKE MASSES)

#### 1. Pancreatic Pseudocysts
*   **Definition & Pathogenesis:** These are the most common cystic lesions of the pancreas. They arise primarily as a complication of the late stages of [[chronic pancreatitis]] or following [[acute pancreatitis]]. 
*   **Morphology:** They are called "pseudo" cysts because they lack a true epithelial lining. Instead, the wall is formed by fibrous and granulation tissue encapsulating necrotic debris, pancreatic enzymes, and blood.

#### 2. Congenital Cystic Disease
*   **Definition:** Anomalous developmental cysts that can involve the pancreas, liver, and [[kidney]] simultaneously.
*   **Morphology:** Usually unilocular, thin-walled, and lined by a uniform layer of cuboidal epithelium. 

---

### TRUE CYSTIC NEOPLASMS

True cystic neoplasms of the pancreas encompass a spectrum of benign, borderline, and frankly malignant tumours. *(The detailed morphological features below are drawn from outside the provided sources).*

#### 1. Serous Cystadenoma (SCA)
Classified as a true benign pancreatic tumour, it is essentially always non-malignant.
*   **Epidemiology:** Predominantly affects women in their 6th to 7th decades of life.
*   **Location:** Can occur anywhere, but frequently found in the body or tail of the pancreas.
*   **Gross Appearance:** Classically described as having a **"sponge-like"** or **microcystic** appearance. It is well-circumscribed and typically contains a central stellate scar that may exhibit dystrophic calcification.
*   **Microscopy:** Composed of small cysts lined by a single layer of cuboidal cells. The cytoplasm is clear and rich in glycogen (stains strongly positive with PAS and is diastase-sensitive).

#### 2. Mucinous Cystic Neoplasm (MCN)
*   **Epidemiology:** Occurs almost exclusively in women, typically perimenopausal (40-50 years).
*   **Location:** Strongly predilects the body and tail of the pancreas.
*   **Gross Appearance:** Forms large, multilocular or unilocular macrocysts filled with thick, tenacious mucin. **Crucially, it does not communicate with the main pancreatic duct.**
*   **Microscopy:** Lined by tall, mucin-producing columnar epithelium. The diagnostic hallmark is the presence of a dense, highly cellular **ovarian-type stroma** beneath the epithelium.
*   **Clinical Behavior:** Can be benign (cystadenoma), borderline, or malignant (cystadenocarcinoma). Complete surgical resection is curative for non-invasive variants.

#### 3. Intraductal Papillary Mucinous Neoplasm (IPMN)
*   **Epidemiology:** More common in men, typically in the 6th to 8th decades of life.
*   **Location:** Predominantly arises in the head of the pancreas.
*   **Gross Appearance:** **Communicates directly with the main pancreatic duct** or its major branches, leading to ductal dilation. Endoscopically, thick mucin may be seen exuding from the Ampulla of Vater.
*   **Microscopy:** Characterized by a papillary proliferation of mucin-secreting cells within the duct. Unlike MCNs, they **lack** an ovarian-type stroma.
*   **Clinical Behavior:** High risk of progression to invasive carcinoma of the pancreas; requires close surveillance or resection.

#### 4. Solid Pseudopapillary Neoplasm (SPN)
*   **Epidemiology:** Rare tumour that primarily affects young women (20-30 years).
*   **Gross Appearance:** Large, well-circumscribed masses that exhibit both solid and cystic/hemorrhagic components.
*   **Microscopy:** Solid sheets of neoplastic cells that characteristically fall away (degenerate) from the delicate blood vessels, creating a "pseudopapillary" architecture.
*   **Genetics:** Strongly associated with activating mutations in the CTNNB1 gene (beta-catenin).

---

### COMPARISON OF MAJOR CYSTIC NEOPLASMS

| Feature | Serous Cystadenoma | Mucinous Cystic Neoplasm | Intraductal Papillary Mucinous Neoplasm |
| :--- | :--- | :--- | :--- |
| **Gender Predilection** | Women (Older) | Women (Middle-aged) | Men (Older) |
| **Typical Location** | Body / Tail | Body / Tail | Head |
| **Duct Communication** | No | No | Yes |
| **Gross Appearance** | Microcystic, central scar | Macrocystic, thick wall | Dilated ducts, mucin extrusion |
| **Histological Hallmark** | Clear, glycogen-rich cells | Ovarian-type stroma | Intraductal papillary growth |
| **Malignant Potential**| Benign (almost always) | Premalignant / Malignant | Premalignant / Malignant |

---

### HIGH-YIELD MNEMONICS

**Mnemonic to differentiate the main pancreatic cysts: "SIMP"**
*   **S** - **S**erious Grandma's Sponge: **Serous cystadenoma** (Older women, spongy/microcystic, benign).
*   **I** - **I**ntraductal Grandpa: **Intraductal papillary mucinous neoplasm** (Older men, head of pancreas, communicates with duct).
*   **M** - **M**other's Ovary: **Mucinous cystic neoplasm** (Middle-aged women, body/tail, ovarian-type stroma).
*   **P** - **P**ancreatitis History / **P**seudopapillary: **Pancreatic pseudocysts** (history of pancreatitis) / **Solid Pseudopapillary Neoplasm** (young women).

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
