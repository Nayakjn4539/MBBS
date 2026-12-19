---
status: pending
tags: []
subject: Obstetrics
topic: Medical And Surgical Illnesses Complicating Pregnancy
up: 145
---

# Epilepsy and Psychiatric Disorders in Pregnancy

# [[Epilepsy]] in Pregnancy

## Preconceptional Counseling and Care
- Thorough education and counseling are essential.
- The goal is to achieve monotherapy utilizing the least teratogenic medication.,
- **Discontinuation of Antiepileptic Drugs (AEDs)** may be considered in suitable candidates meeting specific criteria:
  - Seizure-free for 2 to 5 years.
  - Single seizure type.
  - Normal neurological examination and normal intelligence.
  - Normal [[electroencephalogram]] (EEG) that has normalized with treatment.
- **[[Folic Acid]] Supplementation**: Initiate at least 1 month before conception. While the general dose is 1 mg/day, it is increased to **4 mg/day** for women on AEDs to prevent [[neural tube defects]] (NTDs).,,

## Maternal and Fetal Risks
- **Maternal**: Free levels of most [[anticonvulsants]] decrease during pregnancy due to reduced absorption, increased hepatic metabolism, and increased renal clearance.
- **Fetal**: 
  - Increased risk of congenital malformations and neonatal bleeding, particularly with polytherapy.
  - *Mnemonic for major teratogenic AEDs: **V**ery **P**roblematic*
    - **V**alproate: Strongly associated with neural tube defects (NTDs).,
    - **P**henytoin: Can cause fetal hydantoin syndrome.

### Table: Teratogenic Effects of Common Antiepileptic Drugs
| Antiepileptic Drug | Major Fetal Risks |
| --- | --- |
| Valproate | Neural tube defects (NTDs) |
| [[Phenytoin]] | Fetal hydantoin syndrome |
| [[Lamotrigine]] | Generally considered safer; no enzyme induction |

## Management During Pregnancy
- **Differential Diagnosis**: The diagnosis of idiopathic epilepsy is one of exclusion. Always rule out other causes of new-onset seizures such as head trauma, drug withdrawal, cerebral infections, brain tumors, arteriovenous malformations (AVMs), and most importantly, [[eclampsia]].,
- **Pharmacotherapy**: 
  - Maintain the chosen drug at the lowest effective dose and monitor serum levels regularly.
  - Commonly used drugs: [[phenobarbitone]] (60–180 mg/day), phenytoin (150–300 mg/day), [[carbamazepine]] (0.8–1.2 gm/day), and lamotrigine (300–500 mg/day). *Note: Lamotrigine is not an enzyme inducer.*
  - Avoid polytherapy. Substitute highly teratogenic drugs (like valproate) with lesser teratogenic ones before pregnancy if possible.
- **Prenatal Diagnosis**:
  - Screen with maternal serum alpha-fetoprotein (MSAFP) at 16 weeks to detect open NTDs.,
  - Perform a detailed fetal anatomy scan (Level II USG) at 18 weeks, incorporating fetal echocardiography.
- **Prevention of Hemorrhage**:
  - Administer [[Vitamin K]] (10 mg/day orally) to the mother in the last two weeks of pregnancy (from 36 weeks onward) to prevent hemorrhagic disease of the newborn.,

## Intrapartum and Postpartum Care
- Acute fits are controlled by IV phenytoin (slow loading dose of 15–20 mg/kg) or [[benzodiazepines]] (10–20 mg slow IV). Fosphenytoin is preferred due to fewer side effects.,
- The newborn is given Vitamin K (1 mg IM) after birth.
- **Breastfeeding**: Not contraindicated. Although antiepileptic medications are excreted into breast milk to a variable degree, the overall benefits of breastfeeding outweigh the risks.

> [!warning] Diagram Alert
> Flowchart detailing the stepwise management of a pregnant patient presenting with new-onset seizures, differentiating eclampsia from epilepsy

---

# Psychiatric Disorders in Pregnancy

## Overview
- Pregnancy is a period of significant physiological and psychological change, correlating with perceived stress. This is exacerbated in women with high-risk pregnancies (e.g., risk of fetal malformation, [[preterm labor]], or medical complications).
- All pregnant patients should be routinely screened for depression, anxiety, domestic violence, and substance abuse.
- Always rule out nonpsychiatric medical conditions or drug reactions before diagnosing a primary psychiatric disorder.

## Common Psychiatric Conditions

### 1. Depression
- An agonizingly painful and disabling disease that is extremely common in the antenatal and postpartum periods.,
- Must be actively asked about, as patients and families often attribute symptoms (low energy, malaise) to normal pregnancy changes or life circumstances.
- **Pharmacotherapy**:
  - Selective serotonin-reuptake inhibitors (SSRIs) and selective norepinephrine-reuptake inhibitors (SNRIs) are generally not considered major teratogens.
  - **Exception**: [[Paroxetine]] is associated with a 1.5- to 2-fold increased risk of cardiac anomalies (e.g., atrial and ventricular septal defects) following first-trimester exposure. The ACOG recommends avoiding it in women planning pregnancy and offering fetal echocardiography for those exposed.,

### 2. Neonatal Behavioral Syndrome
- Occurs in approximately 25% of infants exposed to SSRIs or SNRIs in late pregnancy.
- *Mnemonic for clinical features: **JITH***
  - **J**itteriness
  - **I**rritability
  - **T**one changes (hypertonia or hypotonia) / Thermoregulatory instability
  - **H**ypoglycemia / feeding abnormalities
- **Prognosis**: Typically mild and self-limited, lasting about 2 days. Rare severe cases may show seizures or respiratory failure.

### 3. Psychotic Disorders and [[Schizophrenia]]
- A relentlessly downhill course is not inevitable; remissions and recovery can occur.
- Under the pressures of a busy medical setting (e.g., labor room, operating room), psychotic illnesses can abruptly erupt. 
- Use open-ended questions during history taking, as patients may conceal delusions when answering direct yes/no questions.
- Usually managed in close consultation with a psychiatrist.

### 4. Anxiety Disorders
- Benzodiazepines are useful in acute situations but pose risks of overdose and physical/psychological habituation. Overprescribing should be avoided.,,
- Assess the source of anxiety; many patients dread certain aspects of care due to misinformation. Simple explanations and allowing patients a sense of control can alleviate anxiety significantly.

## Management Principles
- **Collaborative Care**: Best managed using a multidisciplinary approach including obstetricians, psychiatrists, and trained mental health professionals.
- **Risk-Benefit Analysis**: Counseling must weigh the embryonic and fetal risks of medication exposure against the risks of the underlying untreated psychiatric illness.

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
