---
status: pending
tags: []
subject: Pediatrics
topic: Inborn Errors Of Metabolism
up: 460
---

# Mapse Syrup urine Disease

### Maple Syrup Urine Disease (MSUD)

**[[Maple syrup urine disease]] (MSUD)** is an [[Inborn errors of metabolism|inborn error of metabolism]] characterized by an inability to break down branched-chain amino acids (BCAAs). The accumulation of these specific amino acids and their corresponding keto-acids leads to severe neurological decline and systemic toxicity. 

#### Etiology and Pathogenesis
* **Enzyme Defect**: Decreased activity of the branched-chain alpha-ketoacid dehydrogenase (BCKAD) complex.
* **Affected Amino Acids**: The metabolic block prevents the degradation of the BCAAs: **[[leucine]]**, **[[isoleucine]]**, and **[[valine]]**.
* **Toxicity**: High tissue and blood levels of these amino acids (especially leucine) and their corresponding keto-acids cause severe toxicity, leading to brain edema and [[Urea Cycle|encephalopathy]]. 
* **Metabolic State**: Unlike organic acidemias, pronounced dehydration and severe [[metabolic acidosis]] are *not* usual features of acute MSUD. However, mild [[hyperammonemia]] may be present.

#### Genetics
* **Inheritance**: Autosomal recessive.
* **Enzyme Subunits**: The BCKAD is a mitochondrial enzyme with four subunits (E1a, E1b, E2, and E3). Mutations in the specific genes encoding these subunits lead to different types of MSUD (Type 1A, Type 1B, Type 2, and Type 3).

> [!warning] Diagram Alert
> flowchart showing the metabolic block in branched-chain amino acid degradation due to BCKAD deficiency, leading to the accumulation of leucine, isoleucine, and valine

#### Clinical Features
The clinical presentation can be categorized based on the age of onset and severity.

**1. Classic Neonatal Form (Untreated)**
* **12-24 hours after birth**: Sweet, malty, caramel-like or **maple syrup odor** noted in the cerumen (earwax) and urine.
* **2-3 days of age**: Development of ketonuria, excessive irritability, and poor feeding.
* **4-5 days of age**: Deepening encephalopathy manifesting as lethargy, intermittent apnea, opisthotonus, spasticity, and stereotyped movements (such as "fencing" and "bicycling").
* **7-10 days of age**: Progression to coma and central respiratory failure, leading to permanent brain damage or death if untreated.

**2. Intermediate or Intermittent Forms**
* Usually triggered by periods of catabolic stress (e.g., fever, fasting, infections).
* **Infants and Toddlers**: Altered level of consciousness, acute [[dystonia]], and ataxia.
* **Older Individuals**: Cognitive impairment, hyperactivity, anorexia, sleep disturbances, hallucinations, mood swings, focal dystonia, and choreoathetosis.

---

**Mnemonic to remember the accumulated amino acids in MSUD:**
> **I L**ove **V**ermont **Maple Syrup**!
> **I** = **Isoleucine**
> **L** = **Leucine**
> **V** = **Valine**

---

#### Diagnosis
Early diagnosis is crucial to prevent irreversible neurological sequelae.

| Diagnostic Modality | Findings / Implications |
| :--- | :--- |
| **Urine Odor** | Distinctive maple syrup or burnt sugar smell. |
| **Ferric chloride test** | Gives a green color (Note: This can mimic the result seen in [[Phenylketonuria\|phenylketonuria]] due to phenylpyruvic acid). |
| **Dinitrophenylhydrazine test (DNPH)** | Addition of DNPH to urine produces a yellow-white precipitate indicating the presence of branched-chain keto-acids. |
| **Plasma Amino Acid Analysis** | *Definitive biochemical test*. Shows 5- to 10-fold elevated plasma concentrations of **leucine**, **isoleucine**, **valine**, and the presence of **allo-isoleucine** (pathognomonic). |
| **Molecular genetic testing** | Confirms the specific DNA mutation in the BCKAD complex subunits. |

#### Management
Effective management requires immediate clearance of toxins during acute crises, followed by strict lifelong dietary modification.

**Acute Emergency Management (Metabolic Crisis)**
* Rapid reduction of plasma levels of toxic metabolites is the primary goal.
* Start hemodialysis, [[peritoneal dialysis]], or exchange transfusions to clear the extremely high levels of BCAAs rapidly. 
* Manage brain edema, which is a common acute complication.

**Long-Term Maintenance**
* **Dietary Restriction**: Lifelong institution of a specialized diet severely restricted in the three branched-chain amino acids. 
* **Specialized Formulas**: High-calorie, BCAA-free medical formulas, with very judicious supplementation of isoleucine and valine to meet basic physiological needs without causing toxicity.
* **Vitamin Supplementation**: A trial of **[[Vitamin B1|thiamine]]** (Vitamin B1) should be given, as some milder intermediate phenotypes are thiamine-responsive.
* **Surgical Option**: Orthotopic liver transplantation is an effective potential cure for classic MSUD, providing functional hepatic BCKAD enzyme activity.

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
