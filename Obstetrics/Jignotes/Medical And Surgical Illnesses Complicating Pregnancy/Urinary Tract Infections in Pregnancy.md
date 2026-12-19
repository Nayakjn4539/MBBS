---
status: pending
tags: []
subject: Obstetrics
topic: Medical And Surgical Illnesses Complicating Pregnancy
up: 142
---

# Urinary Tract Infections in Pregnancy

### Classification of Urinary Tract Infections in Pregnancy
Urinary Tract Infections (UTIs) in pregnancy encompass a spectrum of conditions affecting the urinary system. Due to anatomical and physiological changes during gestation, pregnant women are at a higher risk for these infections and their complications. 
The clinical presentation is broadly classified into three categories:
1.  **Asymptomatic Bacteriuria (ASB)**
2.  **[[Acute Cystitis]]** (Lower UTI)
3.  **[[Acute Pyelonephritis]]** (Upper UTI)

### Etiology and Microbiology
The causative organisms for UTIs in pregnant women are similar to those in the non-pregnant population. The most frequently isolated pathogens include:
*   ***[[Escherichia coli]]*** (Most common)
*   ***[[Klebsiella]]*** species
*   ***[[Pseudomonas Aeruginosa|Pseudomonas]]*** species

### Clinical Features
The symptomatology depends heavily on the anatomical site of the infection.

#### Acute Cystitis (Lower UTI)
Patients typically present with localized symptoms confined to the lower urinary tract:
*   Urinary frequency and urgency
*   Dysuria (painful urination)
*   Suprapubic pain or discomfort
*   Hematuria 
*   Mild pelvic pain and low-grade fever

#### Acute Pyelonephritis (Upper UTI)
This is a more severe, systemic illness. The classic presentation includes:
*   High fever accompanied by chills
*   Loin pain and renal angle tenderness (costovertebral angle tenderness)
*   Nausea and severe vomiting (can be a medical cause of severe vomiting in early pregnancy)
*   Signs of systemic toxicity, potentially progressing to sepsis syndrome and [[hypovolemic shock]]

### Maternal and Fetal Complications
If left untreated, UTIs—especially pyelonephritis—can lead to severe morbidity:
*   **[[Preterm Labor]]**: Systemic infections and subsequent hypoxemia/acidosis can trigger premature uterine contractions.
*   **[[Definition and Classification of Anemia|Anemia]]**: Endotoxin-induced hemolysis is a frequent complication, with approximately one-third of pyelonephritis patients developing significant anemia.
*   **Sepsis Syndrome**: Progression to septic shock and multiorgan dysfunction.
*   **Teratogenic effects of fever**: High maternal fever in early pregnancy carries a risk of teratogenic effects.

> [!warning] Diagram Alert
> Flowchart detailing the progression from asymptomatic bacteriuria to acute pyelonephritis and systemic complications like sepsis and preterm labor

### Investigations
*   **Urinalysis**: Microscopic examination to demonstrate pus cells (pyuria).
*   **Dipstick Test**: Testing for nitrites helps detect infections by Enterobacteriaceae (positive when colony count is >10^5 cfu/mL).
*   **Urine Culture**: A "clean-catch" midstream urine sample should be sent for culture and antibiotic sensitivity. This is mandatory for suspected pyelonephritis, recurrent infections, and resistant cases.
*   **Renal Sonography**: Indicated if clinical symptoms do not improve after 48–72 hours of antimicrobial therapy, aiming to exclude urinary tract obstruction, hydronephrosis, or renal calculi.
*   **Intravenous Pyelogram**: A modified "one-shot" pyelogram (a single radiograph taken 30 minutes post-contrast injection) may be used if sonography is non-diagnostic and calculi are strongly suspected.

### Management of Urinary Tract Infections

#### Treatment of Asymptomatic Bacteriuria and Cystitis
Empirical oral antibiotic therapy should be initiated and subsequently adjusted based on culture sensitivities. 
*   **Safe antibiotics** include [[Ampicillin]], [[Amoxicillin]], and Cephalosporins. 
*   **[[Nitrofurantoin]] and [[Sulfonamides]]**: These are effective first-line agents beyond the first trimester. They can be used in the first trimester *only* if no suitable alternatives exist, due to minor associations with birth defects. Sulfonamides should be avoided near delivery as they displace bilirubin from protein-binding sites, potentially worsening neonatal [[Hereditary Hyperbillirubinemia|hyperbilirubinemia]].

> **Mnemonic for Safe Oral UTI Drugs in Pregnancy:** 
> **"PACk Nitro"**
> **P**enicillins (Ampicillin)
> **A**moxicillin
> **C**ephalosporins
> **Nitro**furantoin (use with caution in 1st trimester)

#### Management of Acute Pyelonephritis
Acute pyelonephritis requires aggressive inpatient management due to the high risk of systemic complications.
1.  **Hospitalization**: Mandatory for close monitoring.
2.  **Intravenous Hydration**: Administration of IV crystalloids to ensure adequate urinary output and prevent dehydration from fever and vomiting.
3.  **Parenteral Antibiotics**: Immediate initiation of intravenous antibiotics (e.g., Cephalosporins). The patient should be switched to oral antibiotics only after remaining afebrile for at least 48 hours.
4.  **Fever Control**: High fever must be actively lowered using a cooling blanket or [[acetaminophen]] to minimize fetal teratogenic risks in early pregnancy.
5.  **Maternal Surveillance**: Continuous monitoring for signs of sepsis syndrome, including checking urinary output, blood pressure, pulse, temperature, and oxygen saturation.

#### Refractory Cases
If the patient displays a lack of clinical improvement (persistent spiking fever) after 48 to 72 hours of IV therapy:
*   Suspect a complication such as urinary tract obstruction, renal calculi, or a perinephric abscess.
*   Immediate re-evaluation with renal sonography is required.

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
