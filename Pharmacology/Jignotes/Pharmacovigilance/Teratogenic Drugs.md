---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacovigilance
up: 55
---

# Teratogenic Drugs

### Teratogenic Drugs and Pharmacovigilance

Teratogenicity refers to the capacity of a drug or exogenous chemical to induce [[congenital anomalies]] or developmental defects in the fetus when administered to a pregnant woman. In the context of Pharmacovigilance, monitoring the safety of drugs during pregnancy is critical because pregnant women are routinely excluded from pre-marketing clinical trials (Phases I-III). Consequently, the teratogenic potential of many drugs is only discovered through post-marketing surveillance, spontaneous reporting systems, and specific pregnancy exposure registries. 

#### Critical Periods of Fetal Susceptibility
The risk and nature of drug-induced fetal harm depend heavily on the timing of exposure:
*   **Pre-implantation Phase (Conception to Week 2):** "All-or-none" period. Exposure to toxic drugs usually results in fetal death (miscarriage) rather than malformations.
*   **Period of Organogenesis (Weeks 3 to 8):** The most critical window for teratogenesis. Exposure during this time leads to major gross anatomical malformations (e.g., phocomelia, [[neural tube defects]]).
*   **Fetogenesis (Week 9 to Term):** Organs continue to grow and mature. Drugs given in this period generally cause functional abnormalities, growth retardation, or toxic effects rather than gross anatomical defects (e.g., ACE inhibitors causing fetal renal failure).

> [!warning] Diagram Alert
> timeline of pregnancy showing susceptibility to teratogens across the three trimesters highlighting organogenesis as the peak risk period

#### FDA Risk Classification 
Historically, the FDA categorized drugs into five FDA Pregnancy Categories: A, B, C, D, and X (where Category X signifies absolute contraindication, e.g., [[Thalidomide]]). Recently, the FDA replaced this letter-based system with the Pregnancy and Lactation Labeling Rule (PLLR), which provides descriptive summaries of known risks, the data supporting those risks, and clinical considerations to help prescribers make evidence-based decisions.

#### Important Teratogenic Drugs and Their Fetal Effects

| Drug/Class | Specific Teratogenic Effect |
| :--- | :--- |
| **Thalidomide** | Phocomelia (defective development of long bones resulting in seal-like limbs). |
| **[[Phenytoin]]** | Fetal hydantoin syndrome (cleft lip/palate, microcephaly, hypoplastic phalanges, facial dysmorphism). |
| **Valproic acid** | Neural tube defects (e.g., [[Neural Tube defects\|spina bifida]]), cardiovascular defects. (Risk is mitigated by high-dose [[Folic Acid\|folic acid]] supplementation). |
| **[[Carbamazepine]]** | Neural tube defects, facial clefts, and hypoplasia of phalanges. |
| **Warfarin** | [[Vitamin K#Fetal Warfarin Syndrome\|Fetal warfarin syndrome]] (hypoplasia of the nasal bridge, chondrodysplasia punctata, CNS defects). |
| **[[Lithium]]** | Ebstein's anomaly (malformation of the tricuspid valve and right ventricle). |
| **[[Tetracyclines]]** | Discoloration of teeth, altered bone growth, and enamel hypoplasia. |
| **[[Aminoglycosides]]** (e.g., [[Streptomycin]]) | [[Ototoxicity]] (damage to the 8th cranial nerve leading to fetal deafness). |
| **[[ACE Inhibitors\|Angiotensin-Converting Enzyme Inhibitors]]** (e.g., [[Enalapril]]) & **Angiotensin Receptor Blockers** | Fetal renal agenesis, [[oligohydramnios]], hypocalvaria, and neonatal anuria. Contraindicated in pregnancy. |
| **[[Antithyroid drugs]]** (Propylthiouracil, Methimazole) | Fetal goiter and neonatal hypothyroidism. |
| **[[Misoprostol]]** | Mobius syndrome (cranial nerve paralysis), uterine contractions leading to abortion. |
| **Alcohol** | Fetal alcohol syndrome (microcephaly, midfacial hypoplasia, severe mental retardation). |
| **[[Efavirenz]]** | Neural tube defects (though current WHO guidelines are evolving, historically avoided in the first trimester). |

#### Mnemonic for Teratogenic Drugs
To easily remember the major teratogens, use the mnemonic **TERATOGENS**:

*   **T** - **Thalidomide** (Phocomelia)
*   **E** - **Epileptic drugs** (Phenytoin, Valproate, Carbamazepine)
*   **R** - **Isotretinoin** (Vitamin A derivatives like Isotretinoin)
*   **A** - **ACE Inhibitors** / **ARBs** (Renal damage)
*   **T** - **Tetracyclines** (Tooth and bone defects)
*   **O** - **Oral anticoagulants** (Warfarin)
*   **G** - **Gonadal hormones** (Diethylstilbestrol, Androgens)
*   **E** - **[[Effects of Alcohol|Ethanol]]** (Fetal alcohol syndrome)
*   **N** - **NSAIDs** (Premature closure of the ductus arteriosus in the 3rd trimester)
*   **S** - **Streptomycin** & other Aminoglycosides (Ototoxicity)

#### Principles of Prescribing and Pharmacovigilance in Pregnancy
*   Avoid all unnecessary drugs during pregnancy, especially during the first trimester (organogenesis).
*   When pharmacotherapy is strictly required (e.g., for maternal epilepsy, asthma, or hypertension), select the drug with the longest history of safe use (the lowest effective dose).
*   Monotherapy is strongly preferred over polypharmacy to minimize teratogenic risks.
*   Continuous therapeutic drug monitoring may be needed due to pregnancy-induced pharmacokinetic changes (increased volume of distribution, altered renal clearance).
*   Healthcare providers must actively report any suspected [[Tricyclic Antidepressants - Predominantly NA reuptake Inhibitors#Adverse Drug Reactions|adverse drug reactions]] or fetal anomalies to national pharmacovigilance centers to build robust epidemiological safety data.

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
