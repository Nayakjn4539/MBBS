---
status: pending
tags: []
subject: Physiology
topic: Basal Ganglia
up: 1279
---

# Hemiballismus 

## Definition
Hemiballismus is a rare, hyperkinetic movement disorder characterized by violent, involuntary, and unpredictable flinging or flailing movements of the limbs on one side of the body. It is a classic manifestation of damage to specific structures within the basal ganglia circuitry.

## Pathophysiology & The Basal Ganglia Circuitry
The underlying mechanism of hemiballismus involves a disruption in the motor control circuits of the basal ganglia, specifically the indirect pathway. 

*   **Site of Lesion:** The classic anatomic localization for hemiballismus is a lesion in the contralateral [[subthalamic nucleus]] (STN). Because motor pathways cross over (decussation) in the medulla, damage to the right STN causes left-sided symptoms, and vice versa.
*   **Normal Physiology (The Indirect Pathway):**
    1. The striatum sends inhibitory (GABAergic) signals to the external globus pallidus (GPe).
    2. The GPe normally sends inhibitory signals to the subthalamic nucleus. 
    3. The subthalamic nucleus provides vital *excitatory* (glutamatergic) drive to the internal globus pallidus (GPi) and the substantia nigra pars reticulata (SNpr).
    4. The GPi acts as the main inhibitory output of the basal ganglia, keeping the [[thalamus]] (specifically the ventral anterior nucleus and ventral lateral nucleus) in check.
*   **Pathologic Mechanism in Hemiballismus:**
    *   When the subthalamic nucleus is damaged, it loses its ability to send excitatory signals to the GPi.
    *   This leads to *decreased activity* of the GPi.
    *   Because the GPi normally *inhibits* the thalamus, a hypoactive GPi results in **loss of inhibition (disinhibition)** of the thalamus.
    *   The uninhibited thalamus fires excessively to the motor cortex, causing the wild, uncontrolled movements characteristic of the disease.

> [!warning] Diagram Alert
> flowchart showing the basal ganglia indirect pathway highlighting the loss of excitatory output from the lesioned subthalamic nucleus to the internal globus pallidus, leading to thalamic disinhibition

## Etiology
The most frequent cause of damage to the subthalamic nucleus includes:
*   **Vascular Lesions:** Most commonly an acute [[Stroke and Rheumatic Heart Disease|stroke]] (infarction or hemorrhage) affecting the small perforating branches of the posterior cerebral artery that supply the STN.
*   **Neoplasms:** Primary or metastatic brain tumors.
*   **Infections/Inflammation:** Such as [[toxoplasmosis]] or [[multiple sclerosis]] plaques.
*   **Metabolic Abnormalities:** Non-ketotic [[Diabetes Mellitus|hyperglycemia]] in patients with diabetes mellitus can rarely present with hemiballismus.

## Clinical Features
*   **Nature of Movement:** Movements are high-amplitude, violent, continuous, and "ballistic" (flailing or throwing in nature). 
*   **Distribution:** Unilateral (affecting one half of the body). It predominantly affects the proximal musculature of the upper and lower extremities. 
*   **Exacerbating and Relieving Factors:** 
    *   *Increases* with stress, emotion, or voluntary movement.
    *   *Decreases or ceases* entirely during sleep (a characteristic shared with most basal ganglia disorders).
*   **Progression:** Severe movements can lead to extreme exhaustion, dehydration, or injury if not medically managed, but vascular causes often spontaneously resolve or improve over weeks to months.

## Comparison of Basal Ganglia Motor Disorders

| Disorder | Primary Defect / Lesion Site | Clinical Presentation | Nature of Movement |
| :--- | :--- | :--- | :--- |
| **Hemiballismus** | Contralateral subthalamic nucleus | Unilateral, wild, flailing of limbs | Fast, large amplitude, proximal |
| **[[Chorea]]** | Striatum (e.g., [[Huntington's disease]]) | Bilateral, "dance-like" involuntary movements | Fast, jerky, irregular, distal |
| **[[Athetosis]]** | [[Globus pallidus]] / Striatum | Slow, writhing, "snake-like" movements | Slow, continuous, mostly in hands/fingers |
| **Parkinsonism** | Substantia nigra pars compacta | Resting tremor, rigidity, bradykinesia | Hypokinetic, pill-rolling tremor |

## Easy to Remember Mnemonics
*   **Hemiballismus:** Think of "**Half Ballistic**". 
    *   **Hemi** = Half of the body.
    *   **Ballistic** = Violent, flailing, missile-like movements.
*   **STN Lesion:** "**S**winging **T**he **N**et" — damage to the **S**ub**T**halamic **N**ucleus causes swinging/flailing arms.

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
