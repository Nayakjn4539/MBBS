---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1548
---

# Cold pressor test

### Cold Pressor Test (CPT)

*(Note: While the provided sources identify the Cold Pressor Test as a key sympathetic autonomic function test, the detailed procedural steps, normal values, and specific physiological pathways described below are drawn from general medical knowledge outside the provided sources and should be independently verified.)*

#### Definition and Purpose
The Cold Pressor Test is a provocative autonomic function test (AFT) specifically designed to assess the reactivity of the [[Autonomic Nervous System|sympathetic nervous system]]. By exposing the body to a sudden, noxious cold stimulus, it evaluates the integrity of the sympathetic efferent pathways and the subsequent cardiovascular response.

#### Indications
*   Evaluation of suspected autonomic neuropathy (often associated with metabolic diseases like [[diabetes mellitus]]).
*   Assessment of sympathetic reactivity in individuals at risk for cardiovascular events.
*   Part of a comprehensive battery of Autonomic Function Tests (AFTs) alongside deep breathing, postural testing, and the [[Valsalva maneuver]].

> [!warning] Diagram Alert
> Flowchart demonstrating the reflex pathway of the cold pressor test from cutaneous cold stimulus to sympathetic activation, widespread vasoconstriction, and the subsequent blood pressure rise

#### Procedure
1.  **Preparation:** The patient rests comfortably in a supine or seated position in a quiet room for 10 to 15 minutes to establish a stable baseline state.
2.  **Baseline Measurement:** Baseline [[blood pressure]] (BP) and heart rate (HR) are recorded.
3.  **Cold Immersion:** The patient immerses one hand and forearm into a bath of ice water (typically maintained at 4°C) for a duration of 1 to 2 minutes.
4.  **Active Measurement:** BP and HR are measured at specific intervals (e.g., 30 seconds and 60 seconds) during the immersion phase.
5.  **Recovery:** The limb is removed from the ice water, and BP/HR are monitored until they return to baseline levels.

#### Physiological Mechanism
*   **Afferent Limb:** The extreme cold stimulates cutaneous [[thermoreceptors]] and [[nociceptors]]. These pain and temperature signals are transmitted via small, myelinated A-delta fibers and unmyelinated Sensation Of Pain, Itch And Temperature to the [[central nervous system]].
*   **Central Integration:** The signals reach the medullary cardiovascular centers and higher cortical/limbic centers, prompting a widespread reflex response.
*   **Efferent Limb:** There is a rapid, reflex surge in sympathetic neural outflow. 
*   **Effector Response:** Increased release of [[norepinephrine]] causes systemic vasoconstriction (mediated via alpha-1 adrenergic receptors) and an increase in [[cardiac output]] (mediated via beta-1 adrenergic receptors), leading to a transient, physiological spike in blood pressure.

#### Interpretation of Results

| Response Category | Blood Pressure Change | Clinical Significance |
| :--- | :--- | :--- |
| **Normal Response** | Systolic BP ↑ 15–20 mm Hg <br> Diastolic BP ↑ 10–15 mm Hg | Intact sympathetic nervous system reflex arc. |
| **Hyperreactive Response** | Systolic BP ↑ > 20 mm Hg <br> Diastolic BP ↑ > 15 mm Hg | Increased sympathetic reactivity; often observed in individuals predisposed to essential hypertension. |
| **Hyporeactive / Abnormal** | Minimal or no significant rise in BP | Indicates sympathetic dysfunction or central/peripheral autonomic neuropathy. |

#### Mnemonic for the CPT Reflex Arc
**"ICE BP"**
*   **I**mmersion in cold water
*   **C**-fibers and A-delta fibers activated
*   **E**fferent sympathetic surge
*   **B**lood vessels constrict
*   **P**ressure rises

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
