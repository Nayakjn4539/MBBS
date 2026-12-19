---
status: pending
tags: []
subject: Psychiatry
topic: Substance Use
up: 180
---

# Pupillary Changes in Intoxication and Withdrawal

# Pupillary Changes in Substance Intoxication and Withdrawal

The assessment of pupillary size and reactivity is a rapid, non-invasive, and critical component of the psychiatric and neurologic examination. In the context of substance use disorders, pupillary changes provide immediate physiological clues to identify the specific class of substance a patient has ingested or from which they are withdrawing.

### Fundamental Physiology of the Pupil
To understand pupillary changes, it is essential to recall the autonomic nervous system's control over the eye:
*   **Parasympathetic Nervous System:** Controls the sphincter pupillae muscle. Activation causes *miosis* (pupillary constriction).
*   **Sympathetic Nervous System:** Controls the dilator pupillae muscle. Activation causes *mydriasis* (pupillary dilation).

Therefore, substances that depress the central nervous system or mimic parasympathetic tone tend to constrict the pupils, while substances that stimulate the sympathetic nervous system or block parasympathetic receptors lead to dilation.

***

### 1. Substances Causing Pupillary Constriction (Miosis)

**Opioids (Heroin, Morphine, Fentanyl, Methadone)**
*   **Intoxication:** The hallmark sign of opioid intoxication is **pinpoint pupils** (marked miosis). Opioids stimulate the parasympathetic nerve stimulating the oculomotor nerve (Cranial Nerve III), leading to intense pupillary constriction. This is often accompanied by drowsiness, slurred speech, and impaired attention.
*   **Crucial Clinical Exception:** If a patient suffers a severe opioid overdose resulting in profound respiratory depression and subsequent brain *anoxia* (lack of oxygen), the pupils will transition from pinpoint to **dilated**. Dilated pupils in a suspected opioid overdose represent a late, life-threatening sign of brainstem hypoxia.

***

### 2. Substances Causing Pupillary Dilation (Mydriasis)

**Stimulants (Cocaine, Amphetamines, Methamphetamine)**
*   **Intoxication:** Stimulant intoxication is characterized by robust **pupillary dilation**. Cocaine and amphetamines block the reuptake of monoamines (specifically norepinephrine and dopamine) or stimulate their release, leading to a surge in sympathetic nervous system activity. This sympathomimetic toxidrome also presents with tachycardia, hypertension, psychomotor agitation, and diaphoresis.

**Hallucinogens (LSD, Psilocybin, Mescaline)**
*   **Intoxication:** The use of classic hallucinogens strongly induces **pupillary dilation**. The exact mechanism involves complex interactions with serotonin receptors (especially 5-HT2A), which modulate sympathetic outflow. Mydriasis is a prominent and reliable feature, frequently accompanied by perceptual changes (illusions, synesthesias), tremors, tachycardia, and blurred vision.

**Anticholinergics (Atropine, Scopolamine, High-Dose Antihistamines)**
*   **Intoxication:** Although not classical drugs of abuse, these are often ingested for their psychoactive properties or used as adulterants. Anticholinergic toxicity produces **dilated and fixed pupils**. By blocking muscarinic receptors, these agents paralyze the sphincter pupillae. The combination of dilated and fixed pupils with dry skin and mucous membranes should immediately suggest anticholinergic toxicity.

***

### 3. Pupillary Changes in Substance Withdrawal

Withdrawal syndromes typically present with symptoms that are the physiological *opposite* of the substance's intoxication effects, driven by rebound neurochemical mechanisms.

**Opioid Withdrawal**
*   **Clinical Presentation:** Because opioid intoxication causes constriction, the abrupt cessation of heavy, prolonged opioid use leads to rebound sympathetic overactivity and **pupillary dilation**.
*   **Associated Signs:** Mydriasis in opioid withdrawal is accompanied by piloerection (gooseflesh), lacrimation, rhinorrhea, muscle aches, yawning, and severe dysphoria.

**Alcohol and Sedative-Hypnotic Withdrawal**
*   **Clinical Presentation:** While acute alcohol intoxication does not have a definitive hallmark pupillary size, severe alcohol withdrawal (especially Delirium Tremens) involves massive autonomic hyperactivity.
*   **Associated Signs:** This autonomic surge manifests with **mydriasis**, profound diaphoresis, tachycardia, hypertension, and coarse tremors.

***

### Memorable Mnemonics for Exams

*To easily recall which substances do what to the eyes, use these simple memory hooks:*

**For Miosis (Constriction): "POPPY"**
*   **P**inpoint
*   **O**pioid
*   **P**upils
*   **P**oint to
*   **Y**our diagnosis
*(Remember: Opioids make the user sleepy and their pupils "small" and constricted)*

**For Mydriasis (Dilation): "SAW"**
*   **S**timulants (Cocaine, Amphetamines)
*   **A**nticholinergics / **A**cid (LSD/Hallucinogens)
*   **W**ithdrawal (from Opioids and Alcohol)
*(Remember: When your eyes are dilated, you "SAW" everything wide open)*

***

### Summary Table of Pupillary Changes

| Substance Category | Intoxication Effect | Withdrawal Effect | Key Clinical Associations & Mechanisms |
| :--- | :--- | :--- | :--- |
| **Opioids** | **Constriction** (Miosis) | **Dilation** (Mydriasis) | &#8226; Intoxication driven by parasympathetic nerve stimulation.<br>&#8226; *Exception:* Severe overdose with anoxia causes terminal pupillary dilation.<br>&#8226; Withdrawal features piloerection, yawning, and lacrimation. |
| **Stimulants** | **Dilation** (Mydriasis) | No specific pupillary change (Normal to slightly constricted) | &#8226; Driven by massive sympathetic surge (norepinephrine/dopamine).<br>&#8226; Accompanied by psychomotor agitation, tachycardia, and hypertension. |
| **Hallucinogens** | **Dilation** (Mydriasis) | N/A (No classic withdrawal syndrome) | &#8226; Driven by serotonergic (5-HT2A) modulation of sympathetic tone.<br>&#8226; Accompanied by illusions, synesthesias, and intact reality testing. |
| **Alcohol / Sedatives** | Normal or sluggish (Horizontal nystagmus is more prominent) | **Dilation** (Mydriasis) | &#8226; Dilation during withdrawal indicates severe autonomic hyperactivity (e.g., Delirium Tremens).<br>&#8226; Accompanied by tremors, diaphoresis, and hypertension. |
| **Anticholinergics** | **Dilated and Fixed** | N/A | &#8226; Driven by muscarinic receptor blockade.<br>&#8226; Accompanied by dry mucous membranes, flushed skin, and delirium. |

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
