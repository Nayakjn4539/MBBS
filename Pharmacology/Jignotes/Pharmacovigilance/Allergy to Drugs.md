---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacovigilance
up: 54
---

# Allergy to Drugs

### Definition and Characteristics of Drug Allergy

Drug allergy, commonly referred to as drug hypersensitivity, represents an immunologically mediated reaction to a medication. It is a distinct subset of [[Tricyclic Antidepressants - Predominantly NA reuptake Inhibitors#Adverse Drug Reactions|adverse drug reactions]] and must be carefully differentiated from typical pharmacological side effects. 

*   **Independence from Pharmacodynamics:** The allergic reaction produces stereotype symptoms that are entirely unrelated to the pharmacodynamic profile of the administered drug.
*   **Dose-Independent Nature:** Unlike predictable toxicities or side effects, hypersensitivity symptoms can be triggered by exposure to minute doses of the offending agent.
*   **Distinct Time Course:** The onset and duration of an allergic reaction follow a completely different time course compared to the drug's expected therapeutic timeline.
*   **Clarification of Terms:** The term drug hypersensitivity is synonymous with drug allergy, but it is completely distinct from "supersensitivity," which refers to an exaggerated but predictable physiological response to a drug.

### Target Organs 

The immune system primarily mounts allergic responses that manifest in specific regions or systems of the body. The primary target organs affected in drug allergy include:

*   Skin
*   Airways
*   [[Blood vessels]]
*   Blood cells
*   [[Right-Sided Heart Failure#Gastrointestinal Tract|Gastrointestinal tract]]

*Mnemonic to remember target organs of drug allergy:* **B-BAGS**
*   **B**lood cells
*   **B**lood vessels
*   **A**irways
*   **G**astrointestinal tract
*   **S**kin

> [!warning] Diagram Alert
> Flowchart depicting the mechanism of immune-mediated drug hypersensitivity from initial cellular sensitization to symptomatic manifestation in the specific target organs

### Clinical Manifestations and Severity

Allergic reactions can present along a wide spectrum, ranging from mild inconveniences to life-threatening medical emergencies. 

| Reaction Type | Clinical Manifestations | Example Offending Agents |
| :--- | :--- | :--- |
| **Mild to Moderate Allergy** | Itching, uncomplicated rash | [[Penicillins]] |
| **Severe Idiosyncratic Reactions** | [[Stevens-Johnson syndrome]], severe skin eruptions | [[Carbamazepine]], specific antibiotics |
| **Systemic Hypersensitivity** | Fever, rash, malaise, gastrointestinal upset | [[Abacavir]] |
| **Anaphylaxis** | Immediate systemic shock, severe bronchospasm | [[Ampicillin]], [[Antibacterials that Inhibit Cell Wall Synthesis\|Penicillin]] |

*   **Mild to Moderate Reactions:** Itching and rash are commonly reported reactions but are often not life-threatening. 
*   **Severe Idiosyncratic Reactions:** Conditions such as Stevens-Johnson syndrome are considered dermatological emergencies. These can be triggered by the rapid dosage titration of antiepileptic drugs like carbamazepine. 
*   **Systemic Hypersensitivity:** Certain drugs cause severe, multi-system hypersensitivity syndromes. For example, a potentially fatal hypersensitivity reaction to abacavir (linked to the HLA-B5701 allele) presents with fever, rash, and gastrointestinal symptoms.
*   **Anaphylaxis:** A life-threatening systemic reaction that requires immediate intervention; a severe allergy to beta-lactams like ampicillin or penicillin can present as anaphylactic shock.

### Clinical Management and Prevention

The cornerstone of managing drug allergies relies on accurate history-taking, meticulous documentation, and strict risk mitigation strategies.

*   **Proper Documentation:** All patient allergies must be recorded prominently in red ink within the allergy box on the patient's case sheet. If no allergy exists, "No known allergy" should be specified, and any suspected drug allergies must be thoroughly documented to prevent future dispensing errors.
*   **Avoidance and Rechallenge Restrictions:** Patients who experience severe, life-threatening idiosyncratic reactions (such as Stevens-Johnson syndrome or abacavir hypersensitivity) must never be rechallenged with the offending agent.
*   **Desensitization Protocols:** If an offending drug is absolutely essential and life-saving (e.g., penicillin for pregnant patients with [[syphilis]], or antisnake venom), patients may undergo a carefully monitored desensitization procedure using graduated dosage schedules.
*   **Premedication:** In certain high-risk therapies, established premedication protocols (such as utilizing [[epinephrine]] or [[Topical and Systemic Corticosteroids|corticosteroids]]) can be employed prior to drug administration to minimize allergic responses.

### Role of Pharmacovigilance

Pharmacovigilance is the science and activities relating to the detection, assessment, understanding, and prevention of adverse drug reactions (ADRs) or other drug-related problems. Tracking and managing drug allergies is a critical component of this discipline.

*   **Primary Objective:** The main aim is to ensure the safe and rational use of medicines by detecting drug safety problems early and providing timely warnings to healthcare professionals.
*   **Causality Assessment:** Evaluating whether a specific drug actually caused an observed allergic reaction is systematically done using standard probability tools, such as the Naranjo Adverse Drug Reaction Probability Scale or the WHO-UMC scale.
*   **Reporting Mechanisms:** It is the duty of all medical professionals to report suspected [[Oral Contraceptive Pills#Adverse Effects|adverse effects]], including severe allergic reactions, to regional or national pharmacovigilance centers.
*   **Regulatory Actions:** Robust ADR reporting allows for critical updates to package inserts, regulatory restrictions, or even the implementation of a black box warning by the Drug Regulatory Authority if a drug presents severe hypersensitivity risks that outweigh its benefits.

> [!warning] Diagram Alert
> Flowchart showing the Pharmacovigilance ADR reporting cycle from clinical observation and causality assessment to national regulatory action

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
