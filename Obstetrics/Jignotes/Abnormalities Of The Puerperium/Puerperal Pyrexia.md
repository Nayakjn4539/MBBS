---
status: pending
tags: []
subject: Obstetrics
topic: Abnormalities Of The Puerperium
up: 209
---

# Puerperal Pyrexia

### Etiology of Puerperal Pyrexia

Puerperal pyrexia refers to an elevation in maternal temperature during the puerperium. The identification of the underlying source is critical for targeted management. The common causes can be categorized systematically. 

*To easily remember the major causes of postpartum fever, use the classic **"7 W's"** mnemonic:*
1. **Womb:** [[Puerperal sepsis]] (e.g., Endometritis, Metritis)
2. **Wind:** Respiratory complications (e.g., [[Atelectasis]], Pulmonary infection)
3. **Water:** Urinary tract infection / [[Acute pyelonephritis]]
4. **Whappers/Weaning:** [[Breast feeding problems#Breast Engorgement|Breast engorgement]] and [[Breast Feeding\|Mastitis]]
5. **Wound:** Infection of the cesarean section wound, [[episiotomy]], or perineal lacerations
6. **Walking:** Septic thrombophlebitis / [[Deep vein thrombosis]]
7. **Worldly Diseases:** Recrudescence of endemic infections like [[Malaria]] or [[Tuberculosis]] 
*(Note: In some cases, the exact cause remains unknown)*.

> [!warning] Diagram Alert
> flowchart showing the diagnostic approach to a patient presenting with puerperal pyrexia based on the 7 Ws, leading from symptom onset to specific localized examinations

---

### Detailed Breakdown of Specific Causes

#### 1. Uterine and Pelvic Infections (Womb)
*   **Puerperal Sepsis:** Puerperal uterine infection usually extends beyond the endometrium to involve the myometrium and [[Pelvic Fascia#Parametrium|parametrium]]. It is therefore more accurately described as endoparamyometritis or metritis accompanied by pelvic cellulitis.
*   **Necrotizing Fasciitis:** A rare but highly fatal complication of wound infections (abdominal, perineal, or vaginal) that involves the underlying muscle and fascia. 
    *   *Risk Factors:* [[Diabetes mellitus]], obesity, and [[Systemic hypertension|hypertension]].
    *   *Pathogens:* Typically caused by Group A hemolytic streptococcus and is often a polymicrobial infection characterized by profound [[tissue necrosis]].
*   **Massive Uterine Myonecrosis:** Another life-threatening pelvic infection caused by Group A beta-hemolytic streptococcus or [[clostridial infections]], which may necessitate prompt surgical intervention to prevent mortality.

#### 2. Breast-Related Fever (Whappers/Weaning)
*   **Breast Engorgement:** Approximately 15% of women who do not breastfeed will develop postpartum fever strictly from breast engorgement. 
*   **Clinical Picture:** Commonly referred to as "breast fever," the maternal temperature rarely exceeds 39°C. It typically occurs in the first few postpartum days and usually resolves spontaneously within 24 hours. 

#### 3. Respiratory Complications (Wind)
*   **Atelectasis:** Following abdominal delivery, hypoventilation can lead to atelectasis. 
*   **Pathogenesis:** Normal respiratory flora proliferates distal to obstructing mucus plugs in the airway, generating a febrile response.
*   **Prevention:** Routine scheduled coughing and deep breathing exercises following surgery are highly effective.

#### 4. Urinary Tract Infections (Water)
*   While [[Treatment of Urinary Tract Infections|urinary tract infections]] are relatively uncommon postpartum due to the natural physiological diuresis of the puerperium, acute pyelonephritis can still occur.
*   **Clinical Presentation:** The first presenting sign is often fever, which is later followed by costovertebral angle tenderness, nausea, and vomiting.

---

### Management of Puerperal Pyrexia and Sepsis

The principles of management rely on isolating the infection, providing supportive care, and rapidly initiating targeted antimicrobial therapy or surgical source control. 

#### General Care and Monitoring
| Parameter | Intervention / Management Strategy |
| :--- | :--- |
| **Isolation** | Isolate the patient and the baby in a separate room, especially if hemolytic streptococcus is cultured. Restrict excessive visitors. |
| **Nutrition & Hydration** | Maintain adequate fluid and caloric intake via intravenous infusion. |
| **Anemia Correction** | Correct maternal anemia aggressively using oral iron therapy or [[Cross Matching and Principles of Blood Transfusion\|blood transfusion]] if clinically indicated to improve body resistance. |
| **Bladder Drainage** | Insert an indwelling catheter to monitor urinary output accurately and to relieve any [[urinary retention]] caused by a pelvic abscess. |
| **Vitals Charting** | Maintain a strict clinical chart tracking pulse, respiration, temperature, characteristics of the lochial discharge, and fluid intake/output. |

#### Management of Severe Sepsis and Bacteremic Shock
If puerperal pyrexia progresses to bacteremic shock or [[septic shock]], intensive care management is mandatory.
*   **Fluid and Electrolyte Balance:** Monitor central venous pressure (CVP) to guide fluid resuscitation.
*   **Respiratory Support:** Provide supplemental oxygen and mechanical ventilation if necessary to maintain arterial PO2 and PCO2 levels.
*   **Circulatory Support:** Administer vasopressors or inotropes such as [[Dopamine Precursor - Levodopa|dopamine]] or dobutamine to sustain tissue perfusion.
*   **Infection Control:** Initiate intensive, broad-spectrum antibiotic therapy promptly.
*   **Surgical Source Control:** Perform surgical debridement of all necrotic tissues (e.g., in [[necrotizing fasciitis]]) or remove septic foci (e.g., [[hysterectomy]] in cases of massive uterine myonecrosis). 
*   **Organ Support:** Institute specific treatments like hemodialysis if the patient develops [[acute renal failure]].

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
