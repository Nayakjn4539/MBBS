---
status: pending
tags: []
subject: Pharmacology
topic: Local Anesthetics
up: 368
---

# Intravenous Regional Anaesthesia

### Intravenous Regional Anaesthesia (Bier's block)

### Overview
Intravenous regional anaesthesia (IVRA), also known as Bier's block, is a technique used for the rapid anaesthetization of an extremity (typically the arm below the elbow or the leg below the knee). It relies on the vasculature to deliver the local anaesthetic solution directly to the nerve trunks and nerve endings.

### Indications
*   **Minor Surgeries:** Ideal for procedures on the upper or lower limbs that are expected to be completed within **40 to 60 minutes** (up to a maximum of 1 to 2 hours). 
*   It is more commonly used for the upper limbs but can also be safely applied to the legs and thighs.

### Technique and Administration
The procedure is performed under strict guidelines to ensure the anaesthetic remains localized and does not enter the systemic circulation prematurely:
1.  **Cannulation:** An intravenous cannula is inserted into a distal vein of the scheduled limb.
2.  **Exsanguination:** The limb is elevated to allow venous drainage by gravity and tightly wrapped with an Esmarch bandage (an elastic rubber bandage) to force the blood out of the limb and achieve maximal exsanguination.
3.  **Tourniquet Application:** A proximally located tourniquet is applied and inflated to a pressure at least 50 mm Hg (up to 100–150 mm Hg) above the patient's systolic blood pressure to prevent the re-entry of blood.
4.  **Injection:** The Esmarch bandage is removed, and a dilute, plain local anaesthetic solution is injected slowly into the cannula under pressure. 
5.  **Diffusion:** The drug diffuses in a retrograde manner from the peripheral vascular bed into the extravascular tissues, blocking the nerves.

> [!warning] Diagram Alert
> Flowchart detailing the sequential steps of performing a Bier's block

### Pharmacodynamics and Kinetics
*   **Onset of Action:** Regional analgesia is produced rapidly, typically within **2 to 10 minutes**.
*   **Duration of Action:** The anaesthesia lasts as long as the tourniquet is inflated and fades within **5 to 10 minutes** after the tourniquet is deflated.
*   **Systemic Absorption:** When the tourniquet is properly released, only about **25%** of the injected drug enters the systemic circulation due to rapid tissue binding and uptake by the peripheral tissues.

### Drug Selection
| Choice | Local Anaesthetic | Clinical Notes |
| :--- | :--- | :--- |
| **Drug of Choice** | Prilocaine | Preferred due to being the least toxic local anaesthetic, possessing a large therapeutic index, and having lower CNS toxicity. |
| **Alternative** | [[Lidocaine]] (Lignocaine) | Commonly used if prilocaine is unavailable. Given as 40 to 50 mL (0.5 mL/kg in children) of a **0.5% solution**. Maximum dose should not exceed **4 mg/kg** in adults. |

**Important Contraindications in Drug Selection:**
*   **No Adrenaline:** It is essential that plain solutions are used; solutions containing adrenaline (epinephrine) or other vasoconstrictors must be avoided.
*   **No Bupivacaine:** Bupivacaine should **never** be used for IVRA because it is highly toxic and inherently poses a severe risk of lethal cardiotoxicity if it enters the systemic circulation.

### Safety and Tourniquet Guidelines
*   **Minimum Inflation Time:** The tourniquet must remain inflated for **at least 15 to 30 minutes** after the injection, even if the surgical procedure finishes earlier. Deflating it prematurely allows toxic amounts of the local anaesthetic to rapidly enter the systemic circulation, leading to severe systemic toxicity.
*   **Maximum Inflation Time:** Tourniquet inflation is strictly limited to **1 to 2 hours** to prevent pain caused by the tourniquet itself and to avoid ischemic nerve injury.
*   **Complications:** Premature release can lead to central nervous system toxicity and cardiovascular collapse. Occasionally, [[bradycardia]] may occur during the procedure.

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
