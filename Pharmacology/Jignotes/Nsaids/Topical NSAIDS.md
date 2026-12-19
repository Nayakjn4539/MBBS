---
status: pending
tags: []
subject: Pharmacology
topic: Nsaids
up: 184
---

# Topical NSAIDS

### Mechanism of Action
Topical NSAIDs are applied locally to deliver non-narcotic analgesics directly to the site of pain or injury. They produce their therapeutic effects by locally inhibiting the cyclooxygenase enzyme, which halts the local synthesis of [[prostaglandins]] that mediate inflammation and pain. 

### Pharmacokinetics & Distribution
*   **Local Penetration:** Topically applied NSAIDs penetrate the stratum corneum to reach the subcutaneous tissues, muscles, and joints. 
*   **Synovial Accumulation:** [[Diclofenac]] is particularly useful for joint pain because it attains a good concentration in the synovial fluid and remains there for a prolonged period.
*   **Systemic Absorption:** Systemic bioavailability is significantly lower compared to oral administration, maintaining very low plasma concentrations and minimizing systemic distribution.

> [!warning] Diagram Alert
> Flowchart illustrating the percutaneous absorption of topical NSAIDs through the skin layers into the synovial fluid, demonstrating high local concentration versus low systemic blood levels

### Clinical Indications
**1. Musculoskeletal Conditions**
*   Localized [[osteoarthritis]] (especially of superficial joints like the knee and hand).
*   Acute musculoskeletal injuries including sprains, strains, and sports injuries.
*   Localized soft tissue rheumatism and tendinitis.

**2. Ophthalmic Conditions**
*   Management of postoperative ocular inflammation (e.g., following cataract surgery).
*   Relief of ocular itching associated with seasonal allergic conjunctivitis.
*   Inhibition of intraoperative miosis during ocular surgeries.

### Common Topical NSAIDs

| Drug Name | Common Topical Formulations | Primary Clinical Use |
| :--- | :--- | :--- |
| **Diclofenac** | Gel, Patch, Topical Solution, Eye drops | Osteoarthritis of superficial joints, ocular inflammation |
| **Ketorolac** | Eye drops | Postoperative ocular pain, seasonal allergic conjunctivitis |
| **[[Ibuprofen]]** | Gel, Cream | Acute musculoskeletal pain, sprains |
| **Ketoprofen** | Gel, Patch | [[Maxillofacial Trauma#Soft Tissue Injuries\|Soft tissue injuries]], tendinitis |
| **Flurbiprofen** | Eye drops | Inhibition of intraoperative miosis |

*Mnemonic to remember common musculoskeletal topical NSAIDs:*
**"Topical KIDS"** 
*   **K**etoprofen
*   **I**buprofen
*   **D**iclofenac
*   **S**alicylates (topical rubefacients)

### Advantages Over Systemic NSAIDs
*   **Avoids First-Pass Metabolism:** Bypasses hepatic first-pass metabolism and avoids direct gastrointestinal mucosal irritation.
*   **Reduced Toxicity:** Features a markedly decreased incidence of systemic adverse effects, including [[peptic ulcer disease]], renal impairment, and cardiovascular events.
*   **Targeted Delivery:** Maximizes drug concentration exactly where the [[analgesia]] and anti-inflammatory action are required.

### Adverse Effects
While significantly safer than oral formulations, topical NSAIDs can still produce localized and, rarely, systemic adverse effects:
*   **Dermatological:** Application site reactions such as erythema, pruritus, localized burning, and [[Acute Eczematous Dermatitis|contact dermatitis]].
*   **Ophthalmic:** Transient burning or stinging upon instillation, conjunctival hyperemia, and in rare severe cases, corneal ulceration or corneal melting.
*   **Systemic (Rare):** Because a tiny fraction of the drug can enter systemic circulation, extreme caution is still advised in patients with severe aspirin-induced asthma or a history of severe [[anaphylaxis]] to systemic NSAIDs.

*(Note: Specific details regarding the ophthalmic uses of ketorolac/flurbiprofen, exact topical formulations like ketoprofen gels, and localized dermatological adverse effects include information from outside the provided sources and you may want to independently verify that information.)*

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
