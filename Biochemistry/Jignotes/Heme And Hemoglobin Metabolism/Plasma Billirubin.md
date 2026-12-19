---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 590
---
# Plasma Billirubin

### Overview of Plasma Bilirubin

Plasma bilirubin is the principal degradation product of heme metabolism, primarily derived from the breakdown of senescent red blood cells. It circulates in the bloodstream in distinct biochemical forms, and its measurement is a critical diagnostic marker for evaluating liver function and hemolytic disorders. 

**Normal Reference Values:**
*   **Total Plasma Bilirubin:** 0.2 – 1.0 mg/dL.
*   **Unconjugated bilirubin (Indirect):** 0.2 – 0.7 mg/dL.
*   **[[Bilirubin|Conjugated bilirubin]] (Direct):** 0.0 – 0.2 mg/dL (or up to 0.4 mg/dL).

---

### Forms of Bilirubin in Plasma

#### 1. Unconjugated Bilirubin (Indirect Bilirubin)
*   **Properties:** Hydrophobic, non-polar, lipid-soluble, and water-insoluble.
*   **Transport:** Safely transported in the [[Blood|blood plasma]] tightly bound non-covalently to [[albumin]]. 
*   **Renal Excretion:** Because of its water-insolubility and attachment to large albumin molecules, it *cannot* pass through the glomerular filter and is always absent in normal urine.
*   **Toxicity:** Has a high affinity for membrane lipids. If its levels exceed the binding capacity of albumin (as in severe neonatal [[Hereditary Hyperbillirubinemia\|hyperbilirubinemia]]), it crosses the Blood-Brain Barrier and deposits in the [[basal ganglia]], causing a toxic encephalopathy known as [[Pre-Hepatic Jaundice\|kernicterus]].

#### 2. Conjugated Bilirubin (Direct Bilirubin)
*   **Properties:** Hydrophilic, polar, and highly water-soluble.
*   **Formation:** Formed within the [[Bilirubin Metabolism\|hepatocytes]] by the enzymatic action of [[Bilirubin Metabolism|UDP-glucuronyl transferase]], which covalently attaches [[glucuronic acid]] to form bilirubin diglucuronide.
*   **Renal Excretion:** Under normal conditions, it is secreted into the biliary system. However, in disease states where it regurgitates into the bloodstream (e.g., [[Post-Hepatic Jaundice|obstructive jaundice]]), its water-soluble nature allows it to be readily filtered by the kidneys and excreted, causing dark-colored urine (bilirubinuria).

#### 3. Delta Bilirubin (Biliprotein)
*   **Properties:** A unique fraction consisting of conjugated bilirubin covalently linked to albumin.
*   **Clinical Significance:** It possesses a prolonged half-life of 12-14 days (compared to the 4-hour half-life of unbound bilirubin). This prolonged presence explains why bilirubinuria may take longer to resolve in recovering patients with conjugated hyperbilirubinemia.

---

### Measurement: The van den Bergh Reaction

The quantification of plasma bilirubin relies on the [[van den Bergh test]], utilizing diazotized sulfanilic acid (Ehrlich's diazo reagent) to produce a purple-colored azobilirubin complex. 

*   **Direct Positive Reaction:** Conjugated bilirubin, being water-soluble, reacts *immediately* (within 1 minute) with the aqueous diazo reagent to produce a purple color. 
*   **Indirect Positive Reaction:** Unconjugated bilirubin, being water-insoluble, requires the addition of an organic solvent like alcohol (methanol) to dissolve the molecule and allow the reaction to occur.
*   **Biphasic Reaction:** A purple color develops immediately and intensifies further upon the addition of alcohol, indicating abnormal elevations of *both* conjugated and unconjugated forms.

> **Mnemonic for van den Bergh Reaction:**
> **C-D** and **U-I**
> **C**onjugated bilirubin gives a **D**irect reaction (Think: **CD** like a Compact Disc).
> **U**nconjugated bilirubin gives an **I**ndirect reaction (Think: **UI** like User Interface).

---

### Clinical Significance: Hyperbilirubinemia and [[Jaundice]]

When plasma bilirubin levels exceed the normal clearing capacity of the liver, hyperbilirubinemia occurs.

*   **Latent Jaundice:** Plasma bilirubin levels between 1.0 – 2.0 mg/dL (asymptomatic).
*   **Clinical Jaundice (Icterus):** Plasma bilirubin levels > 2.0 mg/dL. At this concentration, bilirubin readily diffuses into connective tissues, causing yellowish discoloration of the [[sclera]], skin, and mucous membranes.

> [!warning] Diagram Alert
> Flowchart demonstrating the stepwise degradation of hemoglobin to unconjugated bilirubin in macrophages, its transport via albumin to the liver, subsequent conjugation, and resulting excretion pathways, highlighting blocks leading to different forms of jaundice.

#### Differential Diagnosis of Jaundice Based on Plasma Bilirubin

| Condition | Total Plasma Bilirubin | Elevated Fraction | van den Bergh Reaction | Urine Bilirubin | Urine Urobilinogen |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Normal** | 0.2 – 1.0 mg/dL | Neither | Negative | Absent | Normal (Trace) |
| **Hemolytic Jaundice (Pre-hepatic)** | Increased | Unconjugated bilirubin | Indirect Positive | Absent (Acholuric) | Markedly Increased |
| **Hepatocellular Jaundice (Hepatic)** | Increased | Both (Conjugated & Unconjugated) | Biphasic | Present | Normal or Decreased |
| **Obstructive Jaundice (Post-hepatic)** | Increased | Conjugated bilirubin | Direct Positive | Present (Choluric) | Absent |

*Data derived from the classification of jaundice and related biochemical findings.*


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
