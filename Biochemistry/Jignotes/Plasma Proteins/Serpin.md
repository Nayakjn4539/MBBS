---
status: pending
tags: []
subject: Biochemistry
topic: Plasma Proteins
up: 614.1
Date: 2026-07-01
Time: 12:16
video link:
---
# SERPIN (Serine Protease Inhibitors)
**SERPINs (Serine Protease Inhibitors)** are a superfamily of naturally occurring, regulatory proteins that inhibit the activity of serine proteases. Once a serine protease completes its specific physiological role (e.g., blood coagulation, fibrinolysis, or complement activation), SERPINs ensure that the enzyme's activity is appropriately terminated, preventing unregulated and potentially destructive tissue damage. Interestingly, while they evolved to regulate proteases in animals, they are also found in plants that lack these proteases entirely.

### Structure and Mechanism of Action

1. **Core Structure:** SERPINs share a highly conserved tertiary structure, characterized by a common core domain consisting of approximately **350 amino acids**.
2. **Irreversible Complex Formation:** SERPINs function by acting as "suicide substrates." They bind to the target serine protease and undergo a massive conformational change. This results in the formation of an **irreversible, stable covalent complex** with the catalytically active serine residue at the active site of the protease, permanently inactivating it.

---

# Key SERPINs in Human Physiology

### 1. Alpha-1-Antitrypsin (AAT) / Alpha-1-Antiproteinase (API)

AAT is the principal and most abundant serine protease inhibitor in human plasma, accounting for $>90\%$ of the alpha-1-globulin fraction. It is a 394-amino-acid glycoprotein synthesized primarily by hepatocytes and macrophages.

- **Target Proteases:** It strongly inhibits **elastase** (which degrades elastin in the lungs), as well as trypsin, chymotrypsin, plasmin, thrombin, and cathepsin.
- **Genetic Polymorphism:** There are at least 75 polymorphic forms of AAT. The normal major genotype is **MM** (phenotype PiM).
- **Oxidative Inactivation:** The protease-binding domain of AAT contains a critical methionine residue (**Met358**). Oxidation of Met358—frequently caused by components of tobacco smoke or industrial pollutants—renders AAT unable to covalently bind and neutralize serine proteases, leading to unregulated elastase activity in the lungs.

### 2. Antithrombin III (AT3)
Antithrombin III is a critical SERPIN that regulates the blood coagulation cascade.

- **Target Proteases:** It inhibits several hydrolases of the clotting cascade, most specifically **thrombin (Factor IIa)** and **Factor Xa**.
- **Heparin Interaction:** While AT3 inhibits thrombin and Factor Xa on its own, its inhibitory efficiency is drastically enhanced by the presence of **heparin** (a highly sulfated glycosaminoglycan). Heparin binding induces a conformational change in AT3 that increases its inhibition of thrombin by a factor of $\sim 9,000$ and Factor Xa by $\sim 17,000$.

### 3. Plasminogen-Activator Inhibitors (PAI) & Plasmin Inhibitors
SERPINs also play an essential role in regulating fibrinolysis (clot dissolution).

- **PAI-1 and PAI-2:** These inhibit Tissue Plasminogen Activator (t-PA) and Urokinase (u-PA), preventing the premature or excessive conversion of plasminogen into active plasmin.
- **Alpha-2-Antiplasmin:** Once plasmin is formed, it is tightly regulated by alpha-2-antiplasmin, which forms an irreversible complex with plasmin's active site, thereby preventing systemic degradation of fibrinogen and other plasma proteins.

---

# Clinical Significance & Pathologies

Dysregulation, genetic mutations, or deficiencies of SERPINs lead to severe clinical manifestations due to unchecked protease activity or toxic intracellular accumulation of misfolded proteins.

### Alpha-1-Antitrypsin (AAT) Deficiency (SERPINA1 Gene Mutation)

AAT deficiency is an autosomal co-dominant condition that classically presents with dual-organ pathology:

1. **Pulmonary Emphysema (Loss of Function):**
    - Normally, AAT protects the delicate alveolar walls from neutrophil elastase.
    - In AAT deficiency (particularly the **ZZ genotype**, producing the PiZ phenotype), secretion of the serpin is drastically reduced. Uninhibited elastase destroys pulmonary elastin, leading to early-onset panacinar emphysema.
    - This is severely exacerbated by smoking due to the oxidative inactivation of the remaining AAT molecules.
2. **Liver Cirrhosis (Gain of Toxic Function):**
    - The PiZ mutation (a substitution of Glutamate 342 by Lysine) causes the AAT protein to misfold.
    - The misfolded proteins form polymeric aggregates within the cisternae of the rough endoplasmic reticulum (RER) of hepatocytes via _loop-sheet polymerization_.
    - This intracellular accumulation causes hepatocyte necrosis, leading to neonatal hepatitis, progressive fibrosis, and eventually liver cirrhosis.

**Therapeutic Intervention:**

- **Augmentation Therapy:** Intravenous administration of purified human SERPINs is utilized as an adjunct treatment for patients with emphysema caused by AAT deficiency to restore antiprotease levels in the lungs.

### Summary of SERPIN-Related Clinical Conditions

|SERPIN|Primary Target(s)|Associated Pathology / Clinical Consequence|
|:--|:--|:--|
|**Alpha-1-Antitrypsin (AAT)**|Neutrophil Elastase, Trypsin|**Deficiency:** Pulmonary emphysema (alveolar destruction) and Hepatic cirrhosis (toxic ER accumulation).|
|**Antithrombin III (AT3)**|Thrombin, Factor Xa|**Deficiency:** Hypercoagulable state leading to recurrent venous thrombosis and pulmonary embolism.|
|**Alpha-2-Antiplasmin**|Plasmin|**Deficiency:** Severe bleeding diathesis due to unchecked systemic fibrinolysis and rapid clot dissolution.|
|**Plasminogen Activator Inhibitor-1 (PAI-1)**|t-PA, u-PA|**Elevated Levels:** Increased risk of thrombosis and atherosclerosis due to impaired physiological clot lysis.|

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
