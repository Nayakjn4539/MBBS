---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 228
---

# Shock

### DEFINITION OF SHOCK
Circulatory shock is a critical syndrome characterized by inadequate tissue perfusion associated with a relative or absolute decrease in [[cardiac output]]. If left untreated, it leads to cellular hypoxia, irreversible tissue damage, and death.

> [!warning] Diagram Alert
> Flowchart demonstrating the progressive cycle of decreased cardiac output, inadequate tissue perfusion, cellular hypoxia, and systemic deterioration in circulatory shock

### CLASSIFICATION AND ETIOLOGY OF SHOCK
Based on the underlying mechanisms that decrease cardiac output, shock is broadly classified into four categories. 

**Mnemonic to remember the types of shock: CHOD**
*   **C**ardiogenic
*   **H**ypovolemic
*   **O**bstructive
*   **D**istributive

| Type of Shock | Pathophysiological Mechanism | Common Causes / Subtypes |
| :--- | :--- | :--- |
| **[[Hypovolemic Shock]]** | Inadequate cardiac output due to a decreased amount of fluid in the vascular system. | • **Hemorrhagic shock**: Acute hemorrhage.<br>• **Traumatic shock**: Severe injury (e.g., bleeding into muscles).<br>• **Surgical shock**: Blood loss during surgery.<br>• **Burn shock**: Severe plasma loss.<br>• **Metabolic disease**: Severe vomiting, diarrhea, diabetic ketoacidosis, adrenal insufficiency. |
| **[[Cardiogenic Shock]]** | Inadequate cardiac output due to decreased myocardial contractility and pump failure. | • Myocardial infarction<br>• [[Cardiac arrhythmias]]<br>• Congestive cardiac disease |
| **Obstructive Shock** | Obstruction to the outflow of blood from the heart leading to decreased cardiac output. | • Cardiac tamponade<br>• [[Aortic stenosis]]<br>• Myocardial tumors |
| **Distributive Shock** | Massive systemic vasodilation causing relative hypovolemia despite normal total [[Blood Volume Measurement\|blood volume]]. | • **Endotoxic shock / [[Septic shock]]**: Gram-negative bacterial endotoxins (lipopolysaccharides) cause severe vasodilatation and depress myocardial activity.<br>• **Anaphylactic shock**: Severe allergic response.<br>• **[[Neurogenic shock]]**: Loss of vasomotor tone due to deep general anesthesia, spinal anesthesia, or prolonged brain ischemia. |

*Note on Traumatic Shock:* It can be deceptive because large muscles (like the rectus femoris or gluteus maximus) can conceal up to 1 liter of blood without a noticeable change in size. Furthermore, crushing muscle injuries cause [[rhabdomyolysis]], releasing [[myoglobin]] that blocks renal tubules and precipitates [[acute renal failure]].

### STAGES OF SHOCK
1. **Compensated Shock (Early/Non-progressive Stage):** Normal compensatory mechanisms (e.g., sympathetic reflexes) are activated immediately to maintain arterial pressure and cardiac output at a life-sustaining level.
2. **Progressive Shock (Reversible Stage):** Without intervention, the condition steadily worsens. Tissue ischemia and accumulation of toxins begin to depress myocardial function, creating a vicious cycle of cardiovascular deterioration.
3. **Irreversible Shock (Refractory Stage):** Tissue damage becomes so severe that despite returning [[blood pressure]] and cardiac output to normal via transfusions or therapies, survival is impossible. The cardiovascular system continues to deteriorate until death ensues.

### COMPENSATORY MECHANISMS
The body attempts to counteract the drop in cardiac output and blood pressure through rapid and intermediate/long-term responses.

#### Rapid Compensatory Mechanisms (Neural)
Operate within seconds to minutes, primarily via the [[Autonomic Nervous System|sympathetic nervous system]]:
*   **Heart:** [[Tachycardia]] (increased heart rate) and increased myocardial contractility to boost output.
*   **Vascular System:** Intense vasoconstriction of arterioles to maintain arterial pressure and redirect blood to vital organs (brain, heart). Venoconstriction increases [[venous return]].
*   **Respiratory System:** Tachypnea (rapid breathing) to maximize oxygenation.
*   **Clinical Presentation:** Patients present with a rapid and thready pulse, cold and pale skin (due to cutaneous vasoconstriction), intense thirst, and restlessness.

#### Intermediate and Long-Term Compensatory Mechanisms (Hormonal/Renal)
*   **[[Renin-Angiotensin-Aldosterone System]] (RAAS):** Induces vasoconstriction and promotes renal sodium/water retention to restore blood volume.
*   **Capillary Fluid Shift:** Fluid moves from the interstitial space into the vascular compartment to restore circulating volume.

### PRINCIPLES OF TREATMENT AND MANAGEMENT
Successful management requires prompt identification of the shock type and specific interventions to restore tissue perfusion.

*   **Fluid Resuscitation:** 
    *   **Whole Blood Transfusion:** Standard for hypovolemic shock (e.g., hemorrhage).
    *   **Plasma Transfusion:** The preferred fluid specifically for burn shock due to massive plasma exudation.
*   **Pharmacological Support:**
    *   **[[Dopamine Precursor - Levodopa|Dopamine]]:** The drug of choice for cardiogenic shock and traumatic shock. It produces renal vasodilation (maintaining kidney function), exerts a positive inotropic effect (increasing cardiac output), and causes systemic vasoconstriction (raising blood pressure).
    *   **[[Glucocorticoids]] (e.g., Cortisol):** Essential to administer alongside vasoconstrictors. Cortisol provides a permissive action that initiates and potentiates the vasoconstrictor effects on blood vessels.
*   **Positioning:** 
    *   **Head-Down Position (Trendelenburg variant):** Raising the foot of the bed utilizes gravity to increase venous return, cardiac output, and cerebral blood flow.
*   **Oxygen Therapy:** Indicated in severe conditions involving reduced tissue oxygenation.
*   **Crucial Contraindications:**
    *   **Do NOT cover the patient with blankets:** A common mistake when a patient feels cold. Over-warming causes [[cutaneous vasodilation]], diverting blood away from vital organs and severely precipitating the shock state. The body should be kept exposed.
    *   **Avoid Sedatives:** Sedatives depress the [[central nervous system]], blunting crucial neural compensatory mechanisms.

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
