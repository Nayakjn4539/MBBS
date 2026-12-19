---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Taste
up: 1507
---

# Dysgeusia

### Dysgeusia (Parageusia)

**Definition**
Dysgeusia, also frequently referred to as parageusia, is a clinical condition characterized by a distorted, altered, or highly unpleasant perception of taste. Patients often experience a constant metallic, foul, salty, or rancid taste, or they may misinterpret a specific tastant (e.g., perceiving a salty food as bitter). In some instances, a patient may experience a taste hallucination, where a distinct taste is perceived despite the absence of any chemical stimulus in the oral cavity.

**Etiology and Risk Factors**
The mechanisms underlying dysgeusia frequently overlap with those causing [[ageusia]] (total absence of taste) or hypogeusia (diminished taste sensitivity). Causes range from local oral cavity issues to central nervous system lesions:

*   **Neurological & Central Disorders:**
    *   Temporal lobe epilepsy: Specifically associated with taste hallucinations, which can serve as a seizure aura.
    *   [[Multiple sclerosis]] and Familial dysautonomia.
    *   Vestibular schwannoma.
*   **Peripheral Nerve Damage:** 
    *   Physical trauma, surgery, or inflammation (such as Bell palsy) causing injury to the lingual nerve or the [[glossopharyngeal nerve]].
*   **Psychological and Neuromodulatory States:**
    *   Disruptions in central [[serotonin]] (5-HT) and [[norepinephrine]] (NE) levels—often occurring in anxiety or depression—can profoundly alter taste perception and thresholds.
*   **Nutritional Deficiencies:** 
    *   Zinc deficiency and Vitamin B3 deficiency (Niacin).
*   **Pharmacological Agents (Drug-Induced):** 
    *   Common adverse effect of medications such as the antihypertensive [[captopril]] and chemotherapeutic agents like [[cisplatin]].
*   **Infections & Local Factors:** 
    *   Poor oral hygiene.
    *   Rare but severe infections like primary ameboid meningoencephalopathy.
*   **Lifestyle & Physiologic Changes:** 
    *   Aging naturally alters taste bud turnover and sensitivity.
    *   Tobacco abuse significantly blunts and distorts taste.

**Clinical Presentation & Diagnostic Features**

| Feature | Clinical Description |
| :--- | :--- |
| **Distorted Perception** | Misinterpreting a real gustatory stimulus (e.g., a sweet dessert tastes overwhelmingly sour or foul). |
| **Phantom Taste** | Experiencing a lingering metallic, salty, or rancid taste at baseline, without eating. |
| **Taste Hallucinations** | Sudden, unprovoked perception of taste; highly indicative of cortical irritation, especially in Temporal lobe epilepsy. |

**Pathophysiology & Neuromodulation**
The central integration of taste involves precise neuromodulation to determine threshold sensitivities. Modulators such as serotonin and norepinephrine play critical roles in establishing these thresholds. For example, the administration of a serotonin reuptake inhibitor reduces sensitivity to sweet and bitter tastes (sucrose and quinine), whereas a norepinephrine reuptake inhibitor alters the thresholds for bitter and sour tastes. Disruption in these neuromodulatory pathways is a key reason why psychiatric conditions frequently present with dysgeusia.

> [!warning] Diagram Alert
> flowchart showing the pathways of taste transduction from the tongue via the facial and glossopharyngeal nerves to the nucleus tractus solitarius, highlighting sites of peripheral nerve injury and central cortical processing anomalies that lead to dysgeusia

**Management and Treatment**
In the majority of cases, dysgeusia is a temporary disturbance. Medical management relies heavily on identifying and correcting the root cause:
1.  **Nutritional Support:** Adding dietary zinc supplements if a zinc deficiency is suspected or confirmed.
2.  **Dental & Local Care:** Aggressively improving oral hygiene.
3.  **Medication Review:** Titrating, switching, or discontinuing offending pharmacological agents (e.g., captopril).
4.  **Managing Systemic Disease:** Treating underlying psychiatric conditions or neurological disorders (e.g., using anti-epileptics for Temporal lobe epilepsy).

**Mnemonic for Causes of Dysgeusia**
To easily recall the vast differential diagnosis for distorted taste, remember **BAD TASTE**:
*   **B**ell palsy / **B**3 deficiency
*   **A**ging / **A**nxiety
*   **D**rugs (Captopril, Cisplatin)
*   **T**emporal lobe epilepsy
*   **A**meboid meningoencephalopathy
*   **S**chwannoma / **S**clerosis (Multiple)
*   **T**obacco abuse
*   **E**ssential minerals low (Zinc deficiency)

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
