---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 593
---
# Conjugated Billirubin

[[Bilirubin|Conjugated bilirubin]] (CB) is the water-soluble, polar form of bilirubin that has been processed by the liver to facilitate its excretion from the body. It plays a central role in heme catabolism and its clinical evaluation is vital in diagnosing various forms of [[jaundice]] and hepatobiliary disease.

#### Formation and Conjugation Process
After the breakdown of senescent red blood cells by the [[mononuclear phagocyte system]], the resulting [[Bilirubin Metabolism\|unconjugated bilirubin]] (UCB) is transported through the blood bound to [[Albumin\|serum albumin]]. Upon reaching the liver, UCB is taken up by the [[Bilirubin Metabolism|hepatocytes]] and undergoes conjugation. 

*   **Subcellular Location:** The conjugation reaction occurs within the [[endoplasmic reticulum]] of the hepatocyte.
*   **Reactants:** Unconjugated bilirubin and 2 molecules of UDP-glucuronic acid (glucuronate donor).
*   **Enzyme:** Bilirubin UDP-glucuronosyltransferase (Bilirubin-UGT).
*   **Products:** 
    *   **Bilirubin diglucuronide:** The major form (~80%) excreted in mammals. 
    *   **Bilirubin monoglucuronide:** The minor form (~20%). 
*   **Purpose:** The addition of the highly polar glucuronosyl moieties converts the hydrophobic UCB into a hydrophilic (water-soluble) molecule, which prevents it from crossing the Blood-Brain Barrier and allows it to be excreted into bile.

> [!warning] Diagram Alert
> flowchart showing the uptake of unconjugated bilirubin by the hepatocyte its conjugation via udp glucuronosyltransferase to bilirubin diglucuronide and active secretion into the biliary canaliculus

#### Secretion and Intestinal Fate
*   **Biliary Secretion (Rate-Limiting Step):** Conjugated bilirubin is actively transported against a concentration gradient into the bile canaliculi. This process is mediated by an ATP-dependent pump called the multispecific organic anion transporter (MOAT), commonly known as MRP-2 (Multidrug resistance-like protein 2). 
*   **Intestinal Deconjugation:** Once CB reaches the terminal ileum and large intestine, bacterial enzymes called beta-glucuronidases hydrolyze the glucuronic acid residues, releasing free bilirubin.
*   **Reduction:** Intestinal flora further reduce the bilirubin to colorless tetrapyrroles known as urobilinogens.
*   **Final Excretion:**
    *   **Feces:** Most urobilinogen is oxidized to stercobilin, giving stool its characteristic brown color.
    *   **Urine (Enterohepatic Circulation):** A small portion (10-20%) is reabsorbed into the portal blood. Most is taken up by the liver and re-secreted, but a tiny fraction reaches the kidneys, where it is oxidized to urobilin (giving urine its yellow color).

#### Properties of Conjugated vs. Unconjugated Bilirubin

| Property | Conjugated Bilirubin (Direct) | Unconjugated Bilirubin (Indirect) |
| :--- | :--- | :--- |
| **Water Solubility** | High (Hydrophilic) | Low (Hydrophobic) |
| **Lipid Solubility** | Low | High |
| **Affinity for Brain Tissue** | Does not cross the blood-brain barrier | Readily crosses, can cause [[Pre-Hepatic Jaundice\|kernicterus]] |
| **Renal Excretion** | Filtered and excreted in urine (if elevated) | Not excreted in urine (bound to albumin) |
| **Van den Bergh Reaction** | Reacts immediately (Direct positive) | Requires alcohol to react (Indirect positive) |
| **Normal Plasma Levels** | 0.0 - 0.2 mg/dL | 0.2 - 0.7 mg/dL |

#### Laboratory Diagnosis
*   **Van den Bergh Reaction:** This is the colorimetric assay used to measure serum bilirubin using diazotized sulfanilic acid. 
    *   Conjugated bilirubin reacts directly and rapidly (within 1 minute) in an aqueous solution. Thus, it is clinically reported as **Direct bilirubin**.
    *   Unconjugated bilirubin requires the addition of an organic solvent (like methanol) to react. 
*   **Urine testing:** Normal urine contains no bilirubin. The presence of urinary bilirubin strictly indicates an elevation of *conjugated* bilirubin in the blood, reflecting a hepatobiliary pathology (known as choluric jaundice). Detected chemically via Fouchet's test.

#### Clinical Disorders of Conjugated Bilirubin
Disorders presenting with elevated conjugated bilirubin in the blood (Conjugated Hyperbilirubinemia) predominantly stem from defects in biliary excretion or biliary obstruction.

**1. [[Post-Hepatic Jaundice|Obstructive Jaundice]] (Post-hepatic Jaundice)**
*   **Etiology:** Blockage of the common bile duct by gallstones (cholelithiasis), carcinoma of the head of pancreas, or biliary stricture.
*   **Pathophysiology:** CB cannot reach the intestines and regurgitates back into the bloodstream.
*   **Clinical Findings:** 
    *   High serum conjugated bilirubin and [[alkaline phosphatase]] (ALP).
    *   Dark colored urine (due to excreted CB).
    *   Pale, clay-colored stools (due to lack of stercobilin).
    *   Absent urinary urobilinogen.

**2. [[Dubin-Johnson Syndrome]]**
*   **Genetics:** Autosomal recessive.
*   **Defect:** Mutation in the gene encoding the MRP-2 transporter protein. Causes defective secretion of CB into the bile.
*   **Clinical Findings:** Asymptomatic conjugated hyperbilirubinemia. Grossly **black liver** due to the accumulation of epinephrine metabolites in hepatocyte lysosomes. 

**3. [[Rotor Syndrome]]**
*   **Genetics:** Autosomal recessive.
*   **Defect:** Deficiency of plasma transporters OATP1B1 and OATP1B3, leading to reduced hepatic reuptake of conjugated bilirubin that was pumped into the portal circulation.
*   **Clinical Findings:** Similar to Dubin-Johnson syndrome, but **the liver is NOT black** (normal histology).

> **Mnemonic to remember Dubin-Johnson vs. Rotor Syndrome:**
> **D**ubin-**J**ohnson = **D**ark **J**uice (Black Liver) + Defective pump (**MRP-2**).
> **Rotor** = **R**egular liver (No black pigment).

**4. Delta Bilirubin (Biliprotein)**
*   In prolonged conjugated hyperbilirubinemia (e.g., chronic obstructive jaundice), a fraction of conjugated bilirubin binds covalently to serum albumin.
*   Because it is covalently bound, its half-life mimics albumin (12–14 days) instead of the usual 4 hours for unbound bilirubin. 
*   **Clinical Significance:** Patients may appear jaundiced for weeks even after an obstruction is medically resolved, because the delta bilirubin takes longer to clear from the plasma.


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
