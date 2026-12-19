---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 638
---

# Alpha1-Antitrypsin Deficiency

### **Alpha-1-Antitrypsin Deficiency (AATD)**

**Alpha-1-Antitrypsin Deficiency** is an inherited, autosomal codominant metabolic disorder characterized by abnormally low serum levels of alpha-1-antitrypsin (α-1-AT), which predisposes patients to the development of [[Chronic Liver Disease|liver disease]] (such as cirrhosis) and pulmonary disease (such as [[emphysema]]).

#### **Normal Physiology**
*   Alpha-1-antitrypsin is a glycoprotein normally synthesized in the rough endoplasmic reticulum (RER) of [[Bilirubin Metabolism|hepatocytes]].
*   It functions as the body's most potent circulating protease inhibitor (Pi). 
*   Its primary physiological role is to inhibit various protease enzymes—particularly neutrophil elastase, cathepsin G, and proteinase 3—thereby preventing them from excessively breaking down elastin and [[Alveolar-Capillary Membrane|collagen]] in tissues such as the alveolar walls of the lungs.

#### **Genetics and Phenotypes**
The gene coding for alpha-1-antitrypsin is highly polymorphic and is located on the long arm of chromosome 14. Expression is autosomal codominant, meaning both inherited alleles contribute to the individual's serum levels. 

| Phenotype | Characteristics and Clinical Significance |
| :--- | :--- |
| **PiMM** | The most common **normal** phenotype, producing adequate, functional α-1-AT. |
| **PiZZ** | The most frequent **abnormal** (homozygous) phenotype leading to severe deficiency. It is highly associated with both [[Primary Biliary Cirrhosis\|liver cirrhosis]] and panacinar emphysema (80% of PiZZ patients develop emphysema). |
| **PiSS** | Associated with severely reduced serum α-1-AT levels and significant liver/lung disease. |
| **Pi-null** | Characterized by nearly total absence of serum α-1-AT, leading to severe clinical manifestations. |
| **PiMZ / PiSZ** | Intermediate (heterozygous) phenotypes. These individuals have partially reduced enzyme levels and are specifically predisposed to developing [[hepatocellular carcinoma]]. |

#### **Pathogenesis**
The pathogenesis of AATD presents as a "double hit" involving two distinct organ systems:

**1. Hepatic Injury (The "Accumulation" Mechanism)**
*   A mutation in the gene causes the synthesized alpha-1-antitrypsin to misfold.
*   The abnormally folded protein cannot be secreted into the blood and instead accumulates inside the rough endoplasmic reticulum of hepatocytes.
*   This massive intracellular accumulation causes direct toxic injury and hepatocellular necrosis, ultimately leading to fibrosis and cirrhosis.

**2. Pulmonary Injury (The "Deficiency" Mechanism)**
*   Because the enzyme is trapped in the liver, serum levels of the protease inhibitor plummet.
*   In the lungs, normally occurring [[Leukocyte Classification#Neutrophils|neutrophils]] release elastase and cellular proteases (like proteinase 3) to clear debris/pathogens.
*   Without α-1-AT to act as an antiprotease brake, there is unchecked, progressive enzymatic destruction of the elastic tissue in the alveolar septa.
*   This imbalance leads to early-onset emphysema.

> [!warning] Diagram Alert
> flowchart showing the dual pathogenesis: misfolded protein accumulating in the rough endoplasmic reticulum of hepatocytes causing liver cirrhosis, alongside a simultaneous decrease in serum protease inhibitors leading to unchecked neutrophil elastase activity and alveolar destruction in the lungs

#### **Morphology and Histopathology (Liver Biopsy)**
Diagnosis and morphological confirmation heavily rely on microscopic examination of the liver tissue:
*   **H&E Stain:** The characteristic finding is the presence of round-to-oval, globular, brightly eosinophilic [[Pathogenesis of Viral Infections#Inclusion Bodies|inclusion bodies]] within the cytoplasm of hepatocytes.
*   **Special Stains:** These intracytoplasmic inclusions are highly specific and exhibit two key staining properties:
    *   **PAS positive**: They stain magenta with the periodic acid-Schiff (PAS) reaction.
    *   **Diastase resistant**: The staining persists even after digestion with the diastase enzyme (which normally clears out glycogen), distinguishing it from simple glycogen accumulation.

> **Mnemonic for Liver Biopsy Findings:**
> **PAS**sed the **D**eficient **Z**ebra
> **PAS** = **P**eriodic **A**cid-**S**chiff Positive
> **D** = **D**iastase resistant
> **Z** = Pi**ZZ** phenotype

#### **Clinical Features and Complications**
*   **Liver Manifestations:** Can present as neonatal cholestasis (neonatal hepatitis), or later in life as chronic hepatitis, [[portal hypertension]], and macronodular cirrhosis.
*   **Lung Manifestations:** Presents as severe, early-onset lower-lobe emphysema (often in patients younger than 40).
*   **Malignancy:** Patients with AATD—particularly those with the PiZZ, PiMZ, or PiSZ phenotypes—are at a significantly elevated risk of developing hepatocellular carcinoma.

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
