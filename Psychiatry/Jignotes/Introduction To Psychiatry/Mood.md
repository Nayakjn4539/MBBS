---
status: pending
tags: []
subject: Psychiatry
topic: Introduction To Psychiatry
up: 4
---

# Mood

# Mood in Psychiatry

**Mood** is defined as a pervasive and sustained emotion that colors the individual's total experience and perception of the world. Unlike transient emotional reactions, mood provides the emotional background against which a person lives their daily life. 

### Mood vs. Affect
A fundamental concept in psychiatry is distinguishing between *mood* and *affect*. Understanding this difference is essential for accurately conducting a Mental Status Examination (MSE).

*Mnemonic to remember:* **Mood is the Climate, Affect is the Weather.**

| Feature | Mood | Affect |
| :--- | :--- | :--- |
| **Definition** | The pervasive and sustained feeling tone experienced internally. | The outward, objective expression of the immediate, cross-sectional emotion at a given time. |
| **Analogy** | **Climate** (e.g., a globally hot summer). | **Weather** (e.g., a sudden rainstorm on a summer day). |
| **Assessment** | **Subjective**: It is based on what the patient *says* they feel (e.g., "I feel sad", "I feel angry"). | **Objective**: It is based on what the clinician *observes* (e.g., patient is crying, smiling, or has a flat facial expression). |
| **Duration** | Long-term and stable over a period of time. | Short-term, immediate, and cross-sectional. |

---

### The Spectrum of Mood
Mood exists on a spectrum ranging from severely depressed to severely elevated. 
#### 1. Normal Mood
*   **Euthymic:** A mood in the "normal" range. It implies the absence of depressed or elevated mood.
#### 2. Depressed/Unpleasant Mood
*   **Dysphoric:** An unpleasant mood state, such as pervasive sadness, anxiety, despair, or irritability.
*   **Anhedonia:** The complete inability to experience pleasure from activities that were previously found enjoyable. 
*   **Alexithymic:** A condition where the patient has a severe difficulty or inability to label, describe, or understand their own emotions and mood.
#### 3. Elevated Mood (The 4 E's of Mania)
Elevated mood is an exaggerated feeling of well-being, commonly seen in hypomania and mania. It passes through four distinct stages of increasing severity.
*Mnemonic:* **E**very **E**xcited **E**lephant **E**xplodes
*   **E**uphoria (Mild): An increased sense of psychological well-being and happiness that is not in keeping with ongoing events. Classically seen in *hypomania*.
*   **E**lation (Moderate): A feeling of extreme confidence and enjoyment accompanied by increased psychomotor activity. Classically seen in *mania*.
*   **E**xaltation (Severe): Intense elation accompanied by delusions of grandeur. Seen in *severe mania*.
*   **E**cstasy (Very Severe): An intense, overwhelming sense of rapture or blissfulness. Typically seen in *delirious or stuporous mania*.
#### 4. Other Mood States
*   **Irritable:** A state where the patient is easily annoyed and provoked to anger. This is highly significant in children and adolescents, where it can be a primary presentation of depression or Disruptive Mood Dysregulation Disorder (DMDD).
*   **Expansive:** A lack of restraint in expressing one's feelings, frequently accompanied by an overvaluation of one's own significance or importance.

---

### Assessment of Mood in the Mental Status Examination (MSE)
During the psychiatric interview, the clinician must directly ask about the patient's mood. Because mood is a subjective internal state, **the patient's own words should be recorded verbatim** in the clinical notes.

**Common Questions to Elicit Mood:**
*   "How do you feel?"
*   "How are your spirits?"
*   "Has there been a change in your usual self?"
*   *Crucial Safety Question:* "Do you have thoughts that life is not worth living or that you want to harm yourself?"

**Parameters to Document:**
When documenting mood, the clinician must evaluate four key components:
1.  **Quality:** What is the specific feeling? (e.g., sad, angry, euphoric, empty, guilty, futile).
2.  **Depth/Intensity:** How severe is the mood? (e.g., slight sadness vs. profound despair).
3.  **Stability/Fluctuations:** Does the mood remain constant, or are there rapid shifts (lability)?.
4.  **Reactivity:** Does the mood change in response to environmental stimuli? 
    *   *Note:* Preserved mood reactivity (mood brightens when good things happen) is a hallmark of **Atypical Depression**. Lack of reactivity is characteristic of **Melancholic Depression**.

---

### Pathological Variations of Mood (Mood Disorders)
Pathological mood states form the foundation of major psychiatric illnesses, characterized by significant distress or impairment in social and occupational functioning.

| Disorder Type | Core Feature | Clinical Examples |
| :--- | :--- | :--- |
| **Depressive Disorders** | Pervasive lowering of mood and/or loss of interest. | **Major Depressive Disorder (MDD):** Persistent sad mood/anhedonia lasting at least 2 weeks. <br> **Dysthymia:** Chronic low mood lasting for at least 2 years. |
| **Bipolar Disorders** | Alternating episodes of elevated mood (mania/hypomania) and depressed mood. | **Bipolar I:** At least one manic episode (severe elevation, functional impairment). <br> **Bipolar II:** Hypomanic episodes + Major Depressive Episodes. |
| **Mixed Features** | Simultaneous presentation of both depressed and manic symptoms. | A patient experiencing deep depression alongside racing thoughts and extreme psychomotor agitation (high suicide risk). |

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
