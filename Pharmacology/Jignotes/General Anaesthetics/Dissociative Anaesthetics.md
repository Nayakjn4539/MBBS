---
status: pending
tags: []
subject: Pharmacology
topic: General Anaesthetics
up: 388
---

# Dissociative Anaesthetics

**Definition:** Dissociative anaesthesia is a unique cataleptic state induced by certain drugs where the patient experiences profound [[analgesia]], amnesia, and unresponsiveness to commands, yet may appear to be awake with their eyes open. The patient exhibits spontaneous breathing and involuntary limb movements, appearing disconnected or "dissociated" from their own body and surroundings. 

The prototypical and only clinically used drug in this class is **Ketamine**, which is a congener of the hallucinogen **phencyclidine** (PCP).

### Mechanism of Action
*   **Primary Target:** Ketamine produces its effects primarily by acting as a non-competitive antagonist at the **N-methyl-D-aspartate (NMDA) receptors** in the [[central nervous system]].
*   **Inhibitory Effect:** It blocks the excitatory neurotransmission mediated by the neurotransmitter **glutamate**.
*   Unlike most other [[intravenous anaesthetics]] and sedative-hypnotics (such as [[propofol]] or [[barbiturates]]), it does *not* exert its primary actions via GABAA receptors.

> [!warning] Diagram Alert
> Flowchart depicting Ketamine blocking the NMDA receptor at the synapse, leading to decreased excitatory glutamatergic transmission and the resulting dissociative clinical state

### Pharmacokinetics
*   **Lipid Solubility:** Highly lipophilic, allowing rapid entry across the Blood-Brain Barrier into the brain.
*   **Onset:** Very fast (within 1 to 3 minutes intravenously).
*   **Duration of Action:** Short (10 to 15 minutes after a single injection).
*   **Termination of Action:** The clinical effect is terminated rapidly due to **redistribution** of the drug from the brain to other well-perfused organs, and later to skeletal muscle and adipose tissue.

### Systemic Pharmacological Effects

#### 1. Central Nervous System (CNS)
*   Induces the characteristic dissociated state.
*   Provides profound **analgesia** (a unique and highly beneficial feature compared to other induction agents).
*   Causes amnesia (lasting 1-2 hours).
*   *Cerebral effects:* Increases **cerebral blood flow** (CBF), cerebral metabolic rate of oxygen consumption, and **intracranial pressure** (ICP).

#### 2. Cardiovascular System (CVS)
*   **Cardiostimulatory:** Stimulates central sympathetic outflow by inhibiting the neuronal reuptake of **[[catecholamines]]** (both central and peripheral).
*   Results in increased **heart rate**, increased **[[blood pressure]]**, and increased **[[cardiac output]]**.
*   *Note:* Ketamine inherently has direct negative inotropic properties, but this myocardial depression is usually completely overwhelmed by the strong indirect sympathetic stimulation (unless the patient is critically ill and catecholamine-depleted).

#### 3. Respiratory System
*   **Airways:** It is a potent **bronchodilator**.
*   **Respiration:** Minimal respiratory depression is seen compared to other anaesthetics. Spontaneous respiration is generally well maintained.
*   **Reflexes:** Protective airway reflexes (like coughing and swallowing) remain largely intact, making it safer for maintaining a patent airway.

### Clinical Indications
Ketamine's unique physiological profile makes it the drug of choice in specific clinical scenarios:
1.  **Asthmatic patients**: Highly beneficial due to its potent bronchodilatory properties.
2.  **[[Shock]]**: Excellent for patients with [[hypovolemic shock]] or [[cardiogenic shock]] (because it increases blood pressure, heart rate, and cardiac output).
3.  **Paediatric anaesthesia**: Well-tolerated in children for minor, painful diagnostic or surgical procedures (e.g., fracture setting, burn dressing changes).
4.  **Low-resource or trauma settings**: Extremely safe in emergency or low-technology environments since it maintains airway reflexes and respiratory drive. It is also effective via the intramuscular (IM) route.
5.  **Multimodal analgesia**: Used in sub-anaesthetic doses to reduce opioid consumption and prevent opioid tolerance during surgery.

### Adverse Effects
*   **Emergence Delirium**: The most notorious side effect, characterized by hallucinations, vivid and often terrifying dreams, disorientation, and irrational behavior during recovery from anaesthesia. 
    *   *Management:* Pre-treatment or concurrent use of a benzodiazepine (such as **[[Anticonvulsants#Diazepam|diazepam]]** or **[[Barbiturates and Benzodiazepines|midazolam]]**) significantly reduces the incidence of emergence delirium.
*   **Increased Secretions**: Causes increased salivary and tracheobronchial secretions.
    *   *Management:* Pre-medication with an anticholinergic agent like **[[atropine]]** or **glycopyrrolate** is often required to prevent aspiration and airway irritability.
*   **Increased Muscle Tone**: Can cause involuntary movements, twitching, or hypertonus that might be mistaken for inadequate anaesthesia.

### Contraindications

| Condition | Reason |
| :--- | :--- |
| **[[Cardiovascular Diseases\|Hypertension]]** | Sympathetic stimulation dangerously exacerbates elevated blood pressure. |
| **Ischaemic heart disease** | Increased heart rate and blood pressure massively increase myocardial oxygen demand. |
| **Raised Intracranial pressure** | Ketamine increases cerebral blood flow and ICP, worsening the condition. |
| **[[Stroke and Rheumatic Heart Disease\|Stroke]] / Cerebral Haemorrhage** | High risk of bleeding exacerbation due to elevated blood pressure and ICP. |
| **Psychiatric disorders** | May precipitate or significantly worsen psychotic symptoms and hallucinations. |

### Mnemonic for Ketamine Features:
**"K-E-T-A-M-I-N-E"**
*   **K** - **Kids** (highly useful for paediatric procedures)
*   **E** - **Emergence delirium** (major hallmark side effect)
*   **T** - **Tracheobronchial secretions** increased (needs atropine)
*   **A** - **Analgesia** (profound somatic pain relief)
*   **M** - **Maintains** airway reflexes and respiration
*   **I** - **Increases** HR, BP, and ICP (sympathomimetic)
*   **N** - **NMDA receptor** antagonist
*   **E** - **Eyes** stay open (classic cataleptic state)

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
