---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacodynamics
up: 40
---

# Drug Selectivity

### Drug Selectivity and [[Sensitivity and Specificity|Specificity]]

**Definition and Core Concepts**
*   **Drug selectivity** refers to the ability of a drug to preferentially bind to its intended target molecule (such as a specific receptor or [[Enzyme|enzyme]]) without interacting with other molecules.
*   **Specificity** represents the ultimate degree of selectivity. A pharmacological agent is considered "specific" when it exhibits extremely high selectivity for a single target. 
*   **Off-target effects**: When a drug lacks sufficient selectivity and binds to unintended targets, it frequently leads to [[Hormonal Contraceptives#Side Effects|side effects]] and mechanism-based toxicity. 

> [!warning] Diagram Alert
> log dose-response curves comparing a highly selective drug like salbutamol for bronchodilation versus cardiac stimulation against a non-selective drug like isoprenaline

### Factors Determining Selectivity
The selectivity of a drug is rarely absolute and is heavily influenced by several pharmacological variables:

1.  **Drug Affinity**
    *   The binding affinity of a drug for its molecular target plays a critical role in selectivity.
    *   A high-affinity interaction ensures that therapeutic effects are achieved at low doses, minimizing the chance of off-target binding at therapeutic concentrations.
2.  **Uniqueness of the Binding Site**
    *   **Orthosteric sites**: The active binding sites for endogenous ligands are often highly conserved across receptor subtypes (e.g., the five subtypes of [[muscarinic receptors]]). This structural similarity makes it notoriously difficult to design subtype-selective drugs that target the orthosteric site.
    *   **Allosteric sites**: Pockets outside the active site tend to be more structurally unique and less conserved across related protein families. Targeting these sites with [[Mechanism of Drug Action - Receptors#Allosteric Modulators|allosteric modulators]] offers a sophisticated strategy to achieve exquisite target specificity.
3.  **Drug Concentration and Dosage**
    *   Selectivity is always dose-dependent. As the drug dose or plasma concentration increases, a drug will eventually lose its selectivity and begin to bind to secondary targets, resulting in [[Tricyclic Antidepressants - Predominantly NA reuptake Inhibitors#Adverse Drug Reactions|adverse drug reactions]].

### Selective Toxicity
In the contexts of antimicrobial chemotherapy and cancer chemotherapy, selectivity takes on a specialized meaning:
*   **Selective toxicity** is the principle of using chemical substances to selectively destroy or inhibit pathogens (e.g., bacteria, viruses, fungi) or malignant cells without causing comparable damage to normal host tissues.
*   This relies on exploiting biochemical or structural differences between the infecting organism and the human host (e.g., targeting bacterial cell wall synthesis).

### Examples of Drug Selectivity

| Drug | Target | Selectivity Profile | Clinical Consequence |
| :--- | :--- | :--- | :--- |
| **Salbutamol / Albuterol** | Beta-2 adrenergic receptors | **Highly Selective** | Effectively induces bronchodilation with minimal cardiac stimulation (less [[tachycardia]]). |
| **Isoprenaline** | Beta-1 adrenergic receptors & Beta-2 adrenergic receptors | **Non-selective** | Induces both bronchodilation and profound cardiac stimulation simultaneously. |
| **[[Imatinib]]** | Bcr-Abl protein kinase | **Highly Specific** | Targets the unique ATP-binding site of this specific kinase to safely treat [[chronic myeloid leukemia]]. |
| **[[Fentanyl]]** | Mu-opioid receptors | **Highly Selective** (at lower doses) | Provides potent [[analgesia]], but as doses are escalated to overcome opioid tolerance, it loses selectivity and interacts with other receptor types. |

> **Mnemonic for Beta-Agonist Selectivity:**
> **S**albutamol **S**elects the **2** Lungs (Beta-2 agonist)
> **I**soprenaline is **I**ndiscriminate (Hits **1** Heart and **2** Lungs)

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
