---
status: pending
tags: []
subject: Pharmacology
topic: Nsaids
up: 180
---

# Therapeutic uses of Paracetamol

### Therapeutic Uses of Paracetamol (Acetaminophen)

[[Paracetamol]] (also known as [[acetaminophen]]) is a widely used over-the-counter analgesic and antipyretic medication. While it is often grouped with NSAIDs (NSAIDs), it differs significantly because it possesses weak anti-inflammatory effects and works primarily by inhibiting the cyclooxygenase enzyme within the [[central nervous system]]. 

#### 1. Primary Clinical Indications
*   **As an Analgesic (Pain Relief):** It raises the threshold to painful stimuli and is highly effective for mild to moderate pain of various etiologies. 
    *   Common conditions treated include headache, [[Trigeminal Nerve#Toothache|toothache]], backache, body ache, muscle pain, joint pain, [[bursitis]], neuralgias, and dysmenorrhoea.
*   **As an Antipyretic (Fever Reduction):** It effectively reduces elevated body temperature in patients with [[fever]].
*   **In [[Osteoarthritis]]:** It is utilized as a first-line agent for mild cases of osteoarthritis to provide symptomatic pain relief without exposing the patient to the risks of traditional NSAIDs.
*   **Post-operative Pain:** Formulated as an injectable preparation, it is frequently used in combination with narcotic analgesics (like [[morphine]]) for its opioid-sparing effect.

#### 2. Indications Based on Patient-Specific Safety Profiles
Because paracetamol lacks the typical peripheral cyclooxygenase inhibition seen with other NSAIDs, it is the drug of choice in several special populations:

*   **Pediatric Patients:** It is the analgesic and antipyretic of choice for children with viral infections (such as [[chickenpox]] or [[influenza]]). It is preferred over [[aspirin]] to avoid the risk of [[Reye syndrome]], a potentially fatal condition affecting the liver and brain.
*   **Patients with Gastrointestinal Disorders:** Unlike traditional NSAIDs, paracetamol does not cause gastric irritation, gastric ulceration, or [[Upper GI bleeding|gastrointestinal bleeding]]. It is highly safe to administer to patients with a history of [[peptic ulcer disease]].
*   **Patients with Bleeding Disorders:** Paracetamol does not suppress platelet function and does not prolong bleeding time, making it suitable for patients with bleeding disorders or those undergoing surgical procedures.
*   **Patients with Aspirin Hypersensitivity:** It is highly valuable for patients who exhibit [[Hypersensitivity#Hypersensitivity Reactions|hypersensitivity reactions]] or allergy to aspirin.
*   **Pregnancy and Lactation:** It is considered safe for use across all age groups, including pregnant women and lactating women.

> [!warning] Diagram Alert
> Flowchart demonstrating the preferential selection of paracetamol over traditional NSAIDs based on patient comorbidities (e.g., Peptic Ulcer Disease, Pediatric viral infection, Bleeding disorders).

#### 3. Comparison of Paracetamol vs. Traditional NSAIDs (e.g., Aspirin)

| Feature / Clinical Parameter | Paracetamol | Traditional NSAIDs (e.g., Aspirin) |
| :--- | :--- | :--- |
| **Analgesic Efficacy** | Highly effective for non-inflammatory pain. | Highly effective. |
| **Antipyretic Efficacy** | Highly effective. | Highly effective. |
| **Anti-inflammatory Activity** | Very weak / clinically insignificant. | Strong. |
| **Gastric Toxicity** | Rare; extremely safe for [[Peptic Ulcer Disease\|peptic ulcer]] patients. | High risk of gastric ulceration and bleeding. |
| **Effect on Platelet Function**| No effect; safe in bleeding disorders. | Irreversibly inhibits platelets; prolongs bleeding time. |
| **Pediatric Viral Illness** | Drug of choice. | Contraindicated (Risk of Reye syndrome). |

#### 4. Mnemonic for Therapeutic Uses & Advantages
To remember the broad clinical applicability of Paracetamol, use the mnemonic **PAIN FREE**:

*   **P** - **Pediatrics & Pregnancy** (Safe to use)
*   **A** - **Analgesic** (Effective for mild-to-moderate pain)
*   **I** - **[[Intolerance]]** (Alternative for aspirin hypersensitivity)
*   **N** - **Neuralgias** (Treats nerve, muscle, and joint pain)
*   **F** - **Fever** (Potent antipyretic)
*   **R** - **Reye syndrome** avoided (Safe in childhood viral illness)
*   **E** - **Elderly** (Safe across all extremes of age)
*   **E** - **Erosions** absent (Does not cause gastric ulceration or gastrointestinal bleeding)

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
