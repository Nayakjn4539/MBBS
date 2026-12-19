---
status: pending
tags: []
subject: Pharmacology
topic: Nsaids
up: 166
---

# Adverse effects of NSAIDS

### Adverse Effects of Nonsteroidal Anti-inflammatory Drugs (NSAIDs)

#### 1. Gastrointestinal (GI) System
- **Manifestations**: Dyspepsia, [[gastritis]], nausea, vomiting, gastric bleeding, and [[peptic ulcer disease]].
- **Mechanism**: Inhibition of COX-1 leads to decreased synthesis of protective [[prostaglandins]] (primarily PGE2 and PGI2) which normally increase mucus secretion, bicarbonate secretion, and mucosal blood flow.
- **Prevention/Management**: Co-administration with a proton pump inhibitor (PPI) or [[misoprostol]] (a PGE1 analog). The use of selective COX-2 inhibitors reduces the baseline GI risk.

#### 2. Renal System
NSAIDs have little effect on normal renal function but are critical when renal hemodynamics are challenged (e.g., in dehydration, [[heart failure]], or hepatic cirrhosis).
- **[[Acute kidney injury]] (AKI)**: Inhibition of vasodilator prostaglandins (PGE2, PGI2) leads to unopposed constriction of the afferent arteriole, reducing renal blood flow and glomerular filtration rate.
- **Fluid and sodium retention**: Leading to [[edema]] and worsening of [[Systemic hypertension\|hypertension]] or congestive heart failure.
- **[[Hyperkalemia]]**: Due to decreased Na+ delivery to distal tubules and suppression of prostaglandin-induced renin secretion.
- **Analgesic nephropathy**: Slowly progressive [[Acute renal failure|renal failure]] characterized by papillary necrosis and chronic interstitial nephritis.

#### 3. Cardiovascular System
- **Manifestations**: Increased risk of [[Myocardial Infarction)|myocardial infarction]], [[Stroke and Rheumatic Heart Disease|stroke]], and vascular death.
- **Mechanism**: Imbalance between prothrombotic thromboxane A2 (produced by COX-1 in [[platelets]]) and antithrombotic [[prostacyclin]] (produced by COX-2 in [[Mechanisms maintining Fluidity of Blood|endothelial cells]]). Selective COX-2 inhibitors (e.g., [[celecoxib]]) carry a significant risk, but traditional NSAIDs (except low-dose [[aspirin]]) also increase cardiovascular risk.
- NSAIDs share a black-box warning contraindicating their use for perioperative pain in coronary artery bypass graft (CABG) surgery.

#### 4. Respiratory System / Hypersensitivity
- **Manifestations**: Bronchospasm, rhinitis, [[urticaria]], and [[angioedema]].
- **NSAID-exacerbated respiratory disease (NERD)**: About 10-20% of asthmatics are sensitive to NSAIDs.
- **Mechanism**: Inhibition of the COX pathway shunts [[arachidonic acid]] metabolism towards the [[lipoxygenase pathway]], increasing the production of bronchoconstricting [[leukotrienes]] (e.g., LTC4, LTD4, LTE4).

#### 5. Hematological System
- **Manifestations**: Increased bleeding time, increased risk of hemorrhage.
- **Mechanism**: Inhibition of thromboxane A2 synthesis in platelets impairs platelet aggregation. This effect is reversible for most NSAIDs but irreversible for aspirin.
- Rare effects include [[neutropenia]], [[Drug Induced Thrombocytopenia|thrombocytopenia]], and [[aplastic anemia]] (e.g., with [[indomethacin]]).

#### 6. Central Nervous System (CNS)
- **Manifestations**: Headache, dizziness, [[vertigo]], confusion, and [[tinnitus]].
- Indomethacin is particularly notorious for causing a severe frontal headache, psychosis, and hallucinations, especially in elderly patients.

#### 7. Obstetric and Uterine Effects
- **Manifestations**: Prolonged gestation, delayed labor, and increased risk of [[postpartum hemorrhage]].
- In the fetus, NSAID use in the third trimester can cause premature closure of the [[patent ductus arteriosus]] (though intravenous indomethacin or [[ibuprofen]] is used therapeutically for this exact purpose in premature neonates).

### Specific Drug Toxicities

| **Drug** | **Specific Toxicities & Characteristics** |
| :--- | :--- |
| **Aspirin** | **Salicylism**: Tinnitus, hearing loss, dizziness, and nausea. <br> **Acid-Base Disturbance**: Initial [[respiratory alkalosis]] progressing to [[metabolic acidosis]]. <br> **Reye's syndrome**: Hepatic encephalopathy and [[fatty liver]] in children with viral fevers. |
| **Indomethacin** | High incidence of GI events and CNS side effects (severe frontal headache, confusion, seizures). |
| **[[Paracetamol]] (Acetaminophen)** | *Not a classical NSAID*, but overdose causes severe [[Alcohol Toxicity\|hepatotoxicity]] (centrilobular necrosis) due to depletion of [[glutathione]] and accumulation of N-acetyl-p-benzoquinone imine (NAPQI). Treated with N-acetylcysteine. |

> [!warning] Diagram Alert
> Flowchart showing the shift of arachidonic acid metabolism to the lipoxygenase pathway upon COX inhibition, leading to leukotriene overproduction and subsequent bronchospasm

### Mnemonic for NSAID Adverse Effects

Remember **NSAID**:
- **N** - **Nephrotoxicity** (Acute kidney injury, edema, hypertension)
- **S** - **Stomach issues** (Peptic ulcer disease, bleeding, dyspepsia)
- **A** - **Allergy / [[Asthma]]** (Bronchospasm due to leukotriene shift)
- **I** - **[[Infarction]] / Ischemia** (Increased cardiovascular risk, especially COX-2 inhibitors)
- **D** - **Delayed labor / Ductus arteriosus closure** (Premature closure in the third trimester)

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
