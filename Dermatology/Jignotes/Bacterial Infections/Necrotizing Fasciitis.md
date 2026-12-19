---
status: pending
tags: []
subject: Dermatology
topic: Bacterial Infections
up: 55
---

# Necrotizing Fasciitis

Necrotizing fasciitis is an acute, rapidly progressive, and life-threatening necrotizing infection that primarily involves the fascia. This condition is considered a severe surgical emergency. It may develop *de novo* or occur secondarily following surgery or perforating trauma. 

#### Etiology and Microbiology
The infection is frequently polymicrobial and can be driven by a wide variety of highly virulent bacteria. Both aerobic cultures and anaerobic cultures should always be obtained. 

**Common Causative Organisms:**
*   Microaerophilic beta-hemolytic streptococci
*   Hemolytic staphylococcus
*   Coliforms
*   Enterococci
*   [[Pseudomonas Aeruginosa|Pseudomonas]]
*   Bacteroides

**Special Clinical Variants:**
*   **Fournier gangrene:** A specific form of necrotizing fasciitis spreading along fascial planes that involves the penis, scrotum, or [[perineum]]. It is frequently caused by group A streptococci or a mix of enteric bacilli and anaerobes.
*   **Vibrio vulnificus infection:** Can cause primary sepsis and necrotizing fasciitis, particularly after marine exposures.
*   **Melioidosis:** An infection caused by [[Burkholderia|Burkholderia pseudomallei]] that can uncommonly manifest with necrotizing fasciitis.

#### Clinical Presentation and Timeline
The clinical evolution of necrotizing fasciitis is swift and highly destructive.

| Timeframe | Characteristic Clinical Signs |
| :--- | :--- |
| **24–48 hours** | Rapid onset of redness, pain, and [[edema]]. This quickly progresses to central patches of dusky-blue discoloration, which may or may not develop serosanguineous blisters. |
| **Early hallmark** | **Anesthesia** of the involved skin is a highly characteristic and alarming sign due to the destruction of cutaneous nerves. |
| **Day 4–5** | The affected purple areas undergo full necrosis and become gangrenous. |

> [!warning] Diagram Alert
> Visual flowchart showing the rapid 5-day clinical progression of necrotizing fasciitis from initial localized erythema to full-blown gangrene

#### Diagnosis and Evaluation
Prompt diagnosis is critical to reduce mortality. Diagnosis combines clinical suspicion, imaging, laboratory risk stratification, and surgical exploration.

**1. Imaging**
[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic resonance imaging]] (Magnetic Resonance Imaging) is the most definitive confirmatory test for identifying fascial involvement. 

**2. Laboratory Scoring System**
A distinct scoring system is used to evaluate the risk of a patient having necrotizing fasciitis by stratifying them into low-risk, medium-risk, and high-risk categories. It allocates points based on abnormalities in the following markers:
*   [[C-Reactive Protein#C-Reactive Protein|C-reactive protein]]
*   White blood cell count
*   [[Hemoglobin]]
*   [[Sodium]]
*   [[Kidney function tests|Creatinine]]
*   [[Glucose]]

**3. Bedside Finger Probe Test**
At the bedside, the clinician can infiltrate the affected site with a local anesthetic, make a 2-cm incision down to the fascia, and probe the tissue with a finger. 

> **Mnemonic: "BLM"** (The ominous signs of dead fascia on probing)
> *   **B**leeding is noticeably absent.
> *   **L**ack of tissue resistance to the probing finger.
> *   **M**urky discharge.

**4. Tissue Biopsy**
If a skin biopsy is performed, it should be obtained from normal-appearing tissue directly adjacent to the necrotic zone.

#### Treatment and Management
*   **Surgical debridement:** Early and aggressive surgical debridement is the most essential component of successful therapy.
*   **Medical Therapy:** Administration of appropriate intravenous antibiotics must be initiated immediately.
*   **Systemic Support:** Comprehensive [[Missed Miscarriage#Supportive Care|supportive care]] is required to manage shock and stabilize the patient.

#### Prognosis
Even under the best of clinical circumstances, the mortality rate for necrotizing fasciitis remains high, reaching up to 20%. Neonatal necrotizing fasciitis represents a distinct high-risk group; it most frequently occurs on the abdominal wall and carries a higher mortality rate than adult cases. 

> **Mnemonic: "ADD Time"** (Poor prognostic factors in Necrotizing Fasciitis)
> *   **A**ge over 50
> *   **A**therosclerosis (underlying)
> *   **D**iabetes mellitus (underlying)
> *   **D**elay of more than 7 days in diagnosis and surgical intervention
> *   **T**runk (Infections located on or near the trunk have a worse prognosis than those strictly on the extremities)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
