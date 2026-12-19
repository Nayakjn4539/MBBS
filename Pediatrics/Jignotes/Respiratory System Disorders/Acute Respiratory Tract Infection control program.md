---
status: pending
tags: []
subject: Pediatrics
topic: Respiratory System Disorders
up: 322
---

# Acute Respiratory Tract Infection control program

### Acute Respiratory Infection Control Program

Acute lower respiratory tract infection (LRTI) is one of the leading causes of mortality in children below 5 years of age globally. In developing nations, the etiological agent in LRTI is bacterial in 50–60% of cases. The common bacterial pathogens include *Hemophilus influenzae*, *Streptococcus pneumoniae*, and *[[Staphylococcus aureus]]*. Because these organisms are highly sensitive to inexpensive antimicrobial agents, judicious use of antibiotics like [[cotrimoxazole]] and [[amoxicillin]] can significantly prevent death due to [[pneumonia]]. 

To combat this, the [[World Health Organization#World Health Organization|World Health Organization]] (WHO) recommended a syndromic approach with specific clinical criteria for the diagnosis and management of pneumonia at the [[primary health care]] level, heavily integrated into the Integrated Management of Neonatal and Childhood Illness (IMNCI) guidelines. 

#### Clinical Criteria for Diagnosis
The clinical diagnosis relies on minimal, highly sensitive signs to evaluate the child without needing advanced imaging initially. The two core clinical signs evaluated are:
1. **Rapid respiration** (tachypnea)
2. **Difficulty in respiration** (assessed via lower chest indrawing)

> **Mnemonic: The "6-5-4 Rule" for Fast Breathing**
> To remember the tachypnea cut-offs by age:
> *   **< 2 months:** $\ge$ **60** breaths/min
> *   **2 to 12 months:** $\ge$ **50** breaths/min
> *   **12 months to 5 years:** $\ge$ **40** breaths/min

> [!warning] Diagram Alert
> Algorithm for assessment and classification of a child with cough or difficult breathing according to IMNCI guidelines

---

### Classification and Management: Children Aged 2 Months to 5 Years

If a child presents with a cough or difficult breathing, they must be assessed for rapid respiration, chest indrawing, central cyanosis, and general danger signs (e.g., inability to feed, lethargy, convulsions). The severity dictates the classification and the treatment setting.

**Table: Clinical Classification and Treatment Decisions (2 Months to 5 Years)**

| Category | Essential Features | Treatment Category & Action |
| :--- | :--- | :--- |
| **Cough or Cold (No Pneumonia)** | • No fast breathing <br>• No indicators of severe or very severe pneumonia | **Home care:** <br>• Safe remedy for cough<br>• [[Paracetamol]] for [[fever]]<br>• Advise mother when to return immediately |
| **Pneumonia** | • Fast breathing present<br>• With or without lower chest indrawing <br>• Normal oxygen saturation (>90%) | **Home care:** <br>• Oral amoxicillin (40–50 mg/kg/day in 2–3 divided doses) for 5 days<br>• Note: If [[Common Respiratory symptoms#Wheezing\|wheezing]] is present, trial of rapid acting inhaled bronchodilator given |
| **Severe Pneumonia or Very Severe Disease** | • Lower chest indrawing OR <br>• Any general danger sign: Unable to drink/breastfeed, convulsions, lethargy, unconsciousness, or severe [[Respiratory distress syndrome\|respiratory distress]]<br>• Central cyanosis (SpO2 <90%) | **Inpatient care (URGENT Referral):** <br>• IM/IV benzyl penicillin (50,000 U/kg every 6-hr) OR [[ampicillin]] (50 mg/kg every 6-hr) PLUS [[gentamicin]] (7.5 mg/kg once a day) for 5 days<br>• [[Antibacterials that Inhibit Cell Wall Synthesis\|Ceftriaxone]] as a second-line agent<br>• [[Oxygen therapy]] and supportive care |

*Note: The assessment of wheeze requires a trial of a rapid acting inhaled bronchodilator (up to 3 times, 15-20 minutes apart). After the trial, the child is re-evaluated for fast breathing and chest indrawing to determine the final classification.*

---

### Classification and Management: Infants Less Than 2 Months 

Young infants are at extremely high risk for overwhelming sepsis and can deteriorate rapidly. Therefore, the threshold for defining severe disease and referring to a hospital is much lower. 

**Danger Signs in Young Infants (<2 Months):**
The presence of **ANY** of the following danger signs classifies the illness as a Severe Disease or Possible Serious Bacterial Infection:
*   Fever ($\ge$ 38°C) or [[hypothermia]]
*   Convulsions
*   Abnormally sleepy, lethargic, or difficult to wake
*   [[Stridor]] in a calm child
*   Wheezing
*   Not feeding well or stopped feeding
*   Tachypnea ($\ge$ 60 breaths/minute)
*   Severe chest indrawing
*   Altered sensorium
*   Central cyanosis
*   Grunting
*   Apneic spells
*   Distended abdomen

**Management Protocol for < 2 Months:**
1. **Classification**: Automatically classified as **Severe pneumonia** or **Very severe disease** if any danger sign is present. 
2. **Action**: 
   * URGENT referral to a higher-level facility or hospital.
   * Provide pre-referral treatment: First dose of intramuscular ampicillin and gentamicin.
   * Maintain warmth (prevent hypothermia) during transport.
   * Treat to prevent [[Hypoglycemia in neonate|hypoglycemia]] (e.g., breastmilk or sugar water).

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
