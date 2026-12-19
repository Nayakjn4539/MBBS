---
status: pending
tags: []
subject: Pharmacology
topic: Nsaids
up: 170
---

# Ibuprofen

#### **Overview**
Ibuprofen is a traditional, non-selective Nonsteroidal Anti-Inflammatory Drug (NSAID) with prominent analgesic, antipyretic, and anti-inflammatory properties. It is widely recognized for its favorable safety profile and is commonly available as an over-the-counter (OTC) medication.

#### **Mechanism of Action**
*   Functions as a reversible, non-selective inhibitor of the cyclooxygenase ([[Cyclooxygenase Inhibitors|COX]]) enzymes.
*   By inhibiting COX, it blocks the synthesis of [[prostaglandins]] from [[arachidonic acid]], which is the primary mechanism responsible for its analgesic, antipyretic, and anti-inflammatory effects.

> [!warning] Diagram Alert
> Flowchart showing the inhibition of the cyclooxygenase pathway by Ibuprofen, blocking the conversion of arachidonic acid to prostaglandins

#### **Therapeutic Indications**
| Category | Specific Indications | Notes |
| :--- | :--- | :--- |
| **[[Analgesia]] and Fever** | Simple analgesic and antipyretic | Used similarly to low-dose [[aspirin]]. |
| **Gynecological** | Dysmenorrhoea | Particularly effective because its pain-relieving action is clearly due to prostaglandin synthesis inhibition in the uterus. |
| **Musculoskeletal** | [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]], [[Osteoarthritis]] | Widely prescribed, especially in disorders where pain is more prominent than the underlying inflammation. |
| **Trauma & Surgery** | [[Maxillofacial Trauma#Soft Tissue Injuries\|Soft tissue injuries]], fractures, tooth extraction, [[vasectomy]], post-partum and postoperative pain | Used to suppress swelling, pain, and inflammation. A 400 mg dose is found to be equally or more efficacious than a combination of aspirin (650 mg) + [[codeine]] (60 mg) for dental pain. |
| **Neurological** | Mild [[Migraine]] attacks | Can be used alone (400–800 mg every 8 hours) or combined with [[paracetamol]] or codeine to abort and suppress mild attacks. |
| **Neonatal** | [[Patent ductus arteriosus]] (PDA) | An injectable formulation of ibuprofen serves as an alternative to [[indomethacin]] for the pharmacological closure of a persistent PDA in premature infants. |

#### **Safety and Adverse Effects**
*   **Overall Safety:** It has been rated as the safest traditional NSAID by the spontaneous adverse drug reaction reporting system in the U.K..
*   **Gastrointestinal (GI):** Generally better tolerated than aspirin or indomethacin, but can still cause gastric mucosal damage, dyspepsia, nausea, and [[peptic ulcer disease]] with chronic or high-dose use.
*   **Renal:** Prolonged use of higher doses can cause analgesic nephropathy and salt and water retention. It can also interfere with the antihypertensive effect of [[Classification and mechanism of action of diuretics|diuretics]].
*   **Cardiovascular:** Like all prescription NSAIDs, it carries a class-wide warning for cardiovascular risks (such as [[Myocardial Infarction)|myocardial infarction]] and [[Stroke and Rheumatic Heart Disease|stroke]]), though the risk is conditioned by factors like the administered dose, half-life, and duration of treatment.

#### **Mnemonic: Adverse Effects of NSAIDs**
> **"NSAID"**
> *   **N** - Nephrotoxicity / Nausea
> *   **S** - Stomach ulcers (Peptic ulcer disease)
> *   **A** - [[Asthma]] exacerbation / Allergy
> *   **I** - Interference with platelet function (increases bleeding time)
> *   **D** - Dyspepsia / Diuretics antagonism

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
