---
status: pending
tags: []
subject: Pediatrics
topic: Newborn Care
up: 149
---

# Transport of neonates

### Neonatal Transport

The transport of a sick or premature neonate is a highly critical component of neonatal care. The goal of transport is to move a neonate from a facility with limited resources to a higher-level center (e.g., a center equipped with a special newborn care unit or neonatal intensive care unit) without causing clinical deterioration. 

**Intrauterine transport** (transferring the pregnant mother before delivery) is considered the safest and most effective mode of transport. High-risk deliveries should ideally be anticipated and conducted at centers where the NICU is well-equipped.

#### Indications for Neonatal Transport
Neonates are transported to higher-level facilities when their medical or surgical needs exceed the capabilities of the birth hospital. 

| Category | Specific Indications |
| :--- | :--- |
| **Prematurity and Weight** | • Birth weight < 1,200 g<br>• Gestation < 30 weeks |
| **Respiratory** | • Severe [[Respiratory distress syndrome\|respiratory distress]] requiring advanced continuous positive airway pressure (CPAP) or mechanical ventilation |
| **Neurological** | • Refractory [[neonatal seizures]]<br>• Severe [[perinatal asphyxia]] or hypoxic ischemic encephalopathy |
| **Cardiovascular** | • [[Shock]] not responding to initial fluid resuscitation<br>• Suspected [[congenital heart disease]] |
| **Surgical** | • Major congenital malformations requiring emergency pediatric surgery (e.g., [[diaphragmatic hernia]], tracheoesophageal fistula, [[Anorectal malformation in neonate\|anorectal malformation]]) |
| **Others** | • Severe [[neonatal jaundice]] requiring exchange blood transfusion<br>• Severe [[neonatal sepsis]] or metabolic derangements |

#### Preparation for Transport
The quality of transport is far more beneficial to the child than the mere speed of transport. All deficits related to Airway, Breathing, Circulation, and Disability (ABCD) must be corrected and the neonate must be hemodynamically stabilized *before* initiating the transfer.

**1. Clinical Stabilization of the Neonate**
*   **Airway and Breathing:** Stabilize the airway and ensure adequate ventilation. Provide oxygen therapy or intubate if the neonate is in respiratory failure.
*   **Circulation:** Secure reliable venous access (peripheral intravenous line or umbilical venous catheter). Administer appropriate fluid boluses or inotropic support to correct hypoperfusion and shock.
*   **Temperature Control:** Prevent [[hypothermia]], which is a major risk during transport. Maintain the thermoneutral environment using a transport incubator. If an incubator is not available, utilize [[Kangaroo Mother Care]] (skin-to-skin contact) with the mother or a family member, ensuring the baby is adequately clothed and covered.
*   **Metabolic:** Check and maintain normal blood sugar levels to prevent neonatal hypoglycemia.

**2. Logistical Preparation**
*   **Communication:** Prior communication with the receiving referral facility is an absolute must to ensure bed availability and readiness of the specialist team.
*   **Family Counseling:** Counsel the parents regarding the need for transport, the baby's current condition, and the destination facility.
*   **Documentation:** A detailed referral note or chit must be prepared. All clinical documentation, laboratory results, maternal history, observation charts, and X-rays must accompany the child.
*   **Personnel:** The neonate must be accompanied by appropriate healthcare staff who are trained to manage the airway, IV drips, and transport monitors.

#### The TOPS Score
The TOPS score is a highly useful clinical tool that acts as a predictor of mortality and morbidity in transported neonates. The accompanying transport team must strictly monitor these four parameters:

*   **T** - **Temperature** (Monitor for hypothermia or cold stress)
*   **O** - **Oxygenation** (Ensure adequate SpO2 and absence of cyanosis)
*   **P** - **Pulse** (Monitor heart rate to detect bradycardia or severe tachycardia)
*   **S** - **Sugar** (Prevent hypoglycemia during the transit period)

> **Mnemonic:** Remember **TOPS** to ensure the baby reaches the referral center in top condition!

#### Care During the Journey
*   Continuously monitor vital signs (heart rate, oxygen saturation, temperature).
*   Ensure that any ongoing treatments (e.g., IV fluids, oxygen, or inotropes) are seamlessly continued during the transit.
*   If feeding is possible and the neonate is stable, continue breastfeeding or gavage feeding during the transport.
*   Upon arrival at the destination, provide a comprehensive handover to the receiving team, detailing the events during resuscitation, stabilization, and transport.

> [!warning] Diagram Alert
> Flowchart detailing the stepwise approach to neonatal transport starting from the decision to transport, stabilization of TOPS parameters, logistical arrangements, to handover at the referral NICU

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
