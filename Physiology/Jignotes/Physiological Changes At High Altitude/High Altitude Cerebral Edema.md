---
status: pending
tags: []
subject: Physiology
topic: Physiological Changes At High Altitude
up: 573
---

# High Altitude Cerebral Edema

### High Altitude Cerebral Edema (HACE)

High Altitude Cerebral Edema (HACE) is a severe, life-threatening neurological syndrome associated with high-altitude illness. It is considered the end-stage progression of severe [[Acute Mountain Sickness]] (AMS) and is characterized by marked swelling of the brain tissue. 

#### Pathophysiology
The exact mechanisms underlying HACE involve a cascade of physiological responses to high-altitude [[hypoxia]]:
*   **Hypoxic Trigger:** Exposure to high altitude decreases the partial pressure of oxygen, leading to severe tissue hypoxia.
*   **Vascular Leakage:** The hypoxia induces significant vasodilation and increases capillary permeability within the cerebral vasculature.
*   **Edema Formation:** The compromised blood-brain barrier allows fluid to leak from the capillaries into the brain parenchyma, resulting in frank [[cerebral edema]].
*   **Herniation:** Because the brain is enclosed in a rigid bony skull, the progressive swelling dramatically increases intracranial pressure. In severe and untreated cases, this swelling forces the brain downward, leading to deadly brain herniation through the tentorium.

> [!warning] Diagram Alert
> Flowchart demonstrating the pathophysiological cascade of HACE from high-altitude hypoxia to increased capillary permeability, cerebral edema, increased intracranial pressure, and eventual tentorial herniation

#### Clinical Features
The clinical presentation of High Altitude Cerebral Edema involves a rapid deterioration of neurological status. It requires immediate recognition to prevent fatal outcomes.

| **Clinical Sign/Symptoms** | **Description & Consequences** |
| :--- | :--- |
| **Ataxia** | Loss of full control of bodily movements; often the earliest hallmark sign of HACE. |
| **Disorientation** | Severe confusion, altered mental status, and loss of judgment. |
| **Neurological Deficits** | Can include severe headache, hallucinations, and focal neurological signs. |
| **[[Coma]]** | Progressive unresponsiveness leading to complete loss of consciousness, directly preceding death due to brain herniation. |

#### Management and Treatment
Immediate and aggressive intervention is required to reverse the cerebral swelling and prevent mortality. 

*   **Descent:** The absolute most critical and definitive treatment is **immediate descent** to a lower altitude. 
*   **[[Oxygen Therapy]]:** Prompt administration of 100% oxygen is essential to reverse the underlying hypoxia. If available, placing the patient in a portable hyperbaric chamber can simulate a rapid descent and increase oxygen delivery to tissues.
*   **Pharmacotherapy:**
    1.  **[[Acetazolamide]]:** A diuretic that acts as a carbonic anhydrase inhibitor. It stimulates respiration, increases arterial PaCO2, and specifically reduces the formation of [[cerebrospinal fluid]] (CSF), which helps relieve intracranial pressure.
    2.  **[[Glucocorticoids]]:** Large doses of steroids (such as [[dexamethasone]]) are administered to rapidly decrease capillary permeability and reduce brain swelling, although the exact molecular mechanism remains somewhat unsettled.

> **Mnemonic for HACE Management:** 
> Remember to treat HACE like a **D-O-A-G** (Dog) chasing you down the mountain!
> **D** - **D**escent (Immediate!)
> **O** - **O**xygen therapy
> **A** - **A**cetazolamide 
> **G** - **G**lucocorticoids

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
