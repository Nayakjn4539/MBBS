---
status: pending
tags: []
subject: Biochemistry
topic: Medium Chain Fatty Acids
up: 433
---

# Medium Chain Fatty Acids

### Basic Properties and Sources
Medium Chain Fatty Acids (MCFA) are a specific class of saturated fatty acids characterized by an aliphatic hydrocarbon chain length ranging from 8 to 14 carbon atoms. 

*   **Common Examples:** Capric acid (10C), Lauric acid (12C), and Myristic acid (14C).
*   **Dietary Sources:** Abundantly found in coconut oil, [[Breast milk is ideal & only food for infants till 6 months of age|breast milk]] (human milk), and dairy fats like butter and ghee.
*   **Physiological Role:** Normal skin sebum contains high amounts of lauric acid, which serves as an antimicrobial barrier to prevent bacterial entry into the body.

### Digestion and Absorption
The processing of MCFAs in the gastrointestinal tract is uniquely efficient and vastly different from that of Long Chain Fatty Acids (LCFA).

*   **Bypass of Standard Lipid Digestion:** Unlike LCFAs, the digestion of MCFAs does *not* require pancreatic lipase or [[bile salts]] for emulsification and micelle formation. 
*   **Enzymatic Breakdown:** A specific MCT-specific lipase completely hydrolyzes Medium Chain Triglycerides (MCT) into glycerol and free MCFAs.
*   **Direct Absorption:** MCFAs easily diffuse across the intestinal mucosal cells ([[Absorption of Carbohydrates|enterocytes]]).
*   **No Re-esterification:** Once inside the enterocyte, they do *not* undergo re-esterification into [[triacylglycerols]] and are *not* packaged into [[chylomicrons]].
*   **Portal Transport:** They enter the portal circulation directly and are transported straight to the liver bound to [[Albumin|serum albumin]], completely bypassing the lymphatic system.

> [!warning] Diagram Alert
> flowchart comparing the intestinal absorption and cellular transport pathways of medium chain fatty acids versus long chain fatty acids

### Cellular Metabolism and Mitochondrial Entry
MCFAs are preferentially and rapidly oxidized by peripheral cells for immediate energy and are generally not deposited or stored in adipose tissue.

*   **Carnitine-Independent Entry:** MCFAs enter the [[mitochondria]] directly. They do *not* require the carnitine shuttle (Carnitine palmitoyltransferase-I or CPT-I) to cross the inner mitochondrial membrane.
*   **Rapid Beta Oxidation:** Once inside the mitochondrial matrix, they are quickly activated to Acyl-CoA and undergo beta oxidation to generate Acetyl-CoA and [[Adenosine Triphosphate|ATP]].

### Comparison: Medium Chain vs. Long Chain Fatty Acids

| Feature | Medium Chain Fatty Acids | Long Chain Fatty Acids |
| :--- | :--- | :--- |
| **Carbon Length** | 8 to 14 carbons | 16 carbons and above |
| **Requirement for Bile Salts** | Not required | Absolutely essential |
| **Requirement for Pancreatic Lipase** | Not required | Essential |
| **Intracellular Re-esterification** | No | Yes (forms Triacylglycerols) |
| **Transport Vehicle** | Unesterified, directly into portal vein | Packaged into chylomicrons via lymphatics |
| **Mitochondrial Entry** | Independent of carnitine shuttle | Dependent on carnitine shuttle |
| **Tissue Storage** | Rarely stored in adipose tissue | Actively stored in adipose tissue |

### Clinical Significance and Therapeutic Applications
Because of their rapid, bile-independent absorption and carnitine-independent oxidation, Medium Chain Triglycerides (MCTs) are used as dietary therapy in various medical conditions:

*   **Malabsorption Syndromes:** Extremely useful in patients with defective lipid digestion or absorption, such as steatorrhea, [[Celiac disease]], [[Crohn's disease]], biliary obstruction, and pancreatic insufficiency.
*   **Lymphatic Disorders:** Used in the management of chyluria and chylothorax because they bypass the lacteals and lymphatic drainage entirely.
*   **Transport Defects:** Administered to patients with [[abetalipoproteinemia]] (defective chylomicron formation) and primary carnitine deficiency.

### Pathologies and Associated Disorders

#### 1. Medium Chain Acyl-CoA Dehydrogenase Deficiency (MCAD Deficiency)
*   **Pathophysiology:** An autosomal recessive inborn error of beta oxidation where the enzyme responsible for oxidizing MCFAs is defective. Oxidation halts once the fatty acid chain is reduced to 6-10 carbons.
*   **Clinical Presentation:** Manifests after a period of fasting (e.g., overnight) or intercurrent illness. It is a major recognized cause of [[Sudden Infant Death Syndrome]] (SIDS).
*   **Hallmark Biochemical Findings:**
    *   Severe [[von Gierke Disease|fasting hypoglycemia]] (due to lack of ATP to fuel [[gluconeogenesis]] and high peripheral reliance on glucose).
    *   **Hypoketonemia** (absent or low [[ketone bodies]] due to diminished Acetyl-CoA production).
    *   Accumulation of medium-chain acylcarnitines and dicarboxylic acids in blood and urine.
*   **Management:** Frequent feeding, avoidance of prolonged fasting, and a high-carbohydrate, low-fat diet supplemented with carnitine.

#### 2. Jamaican Vomiting Sickness
*   **Pathophysiology:** Caused by the consumption of the unripe Ackee fruit, which contains the potent toxin hypoglycin A.
*   **Mechanism:** Hypoglycin A irreversibly inhibits both short and medium-chain acyl-CoA dehydrogenases, abruptly halting beta oxidation.
*   **Clinical Presentation:** Severe fasting hypoglycemia, absence of ketone bodies, sudden onset of vomiting, convulsions, coma, and potentially death.

> **Mnemonic for MCAD Deficiency Symptoms:** **MCAD**
> **M**edium-chain dicarboxylic acids accumulate
> **C**oma and Convulsions
> **A**bsent ketones (Hypoketonemia)
> **D**epleted glucose ([[Acute Metabolic Complications of Diabetes Mellitus#Hypoglycemia|Hypoglycemia]])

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
