---
status: pending
tags: []
subject: Physiology
topic: Esophageal Motility
up: 679
---

# Esophageal Peristalsis

### Functional Anatomy of the Esophagus
The esophagus serves as a muscular conduit that transports a food bolus from the [[pharynx]] to the stomach. Proper motility depends heavily on its unique anatomical composition:
*   **Muscle Distribution**:
    *   **Upper one-third**: Composed entirely of striated muscle (skeletal muscle). 
    *   **Middle one-third**: Contains a mixture of striated muscle and smooth muscle.
    *   **Lower one-third**: Composed entirely of smooth muscle.
*   **Sphincters**:
    *   [[Upper esophageal sphincter]] (UES): Remains tonically contracted to prevent the entry of air into the digestive tract during respiration.
    *   [[Lower esophageal sphincter]] (LES): Remains tonically contracted to prevent the reflux of acidic gastric contents.

*Mnemonic for Esophageal Muscle Composition:*
**1-2-1 Rule**: 
*   **1**st third has **1** muscle type (striated muscle).
*   **2**nd third has **2** muscle types (Mixed).
*   **3**rd third has **1** muscle type (smooth muscle).

### Characteristics of Esophageal Peristalsis
Esophageal peristalsis is the coordinated, sequential contraction and relaxation of the esophageal wall that propels the food bolus aborally (towards the stomach).
*   **Lack of Slow Waves**: Unlike the rest of the gastrointestinal tract, the esophagus does not exhibit a [[basal electrical rhythm]] (BER) or slow waves. 
*   **Neurotransmitter Regulation**:
    *   **Contraction (behind the bolus)**: Mediated by excitatory neurotransmitters, primarily [[acetylcholine]] and substance P.
    *   **Relaxation (ahead of the bolus and at the LES)**: Mediated by inhibitory neurotransmitters, primarily [[nitric oxide]] (NO) and vasoactive intestinal polypeptide (VIP).

> [!warning] Diagram Alert
> mechanism of esophageal peristalsis illustrating the bolus of food in the esophageal lumen, with circular muscle contracting behind the bolus via acetylcholine/substance P, and muscle relaxing ahead of the bolus and at the lower esophageal sphincter via nitric oxide and VIP

### Types of Esophageal Peristalsis

#### 1. Primary Peristalsis
*   **Trigger**: Initiated voluntarily by the act of [[deglutition]] (swallowing). It can be triggered by swallowing food, air, or saliva. 
*   **Regulatory Center**: Governed by the swallowing center located in the medulla oblongata.
*   **Efferent Pathway**: Transmitted via the vagus nerve. The striated muscle receives somatic vagal fibers, while the smooth muscle is regulated via vagal parasympathetic outflow modifying the intrinsic myenteric plexus.
*   **Mechanics**: A peristaltic ring of contraction forms behind the swallowed material and sweeps down the esophagus at a speed of approximately **4 cm/s**. 
*   **Transit Time**: It takes approximately 10 seconds for the bolus to travel the entire length of the esophagus.
*   *Note*: While gravity assists the fall of liquids in an upright position, the propulsive force of primary peristalsis is strong enough that a person can swallow food while standing on their head.

#### 2. Secondary Peristalsis
*   **Trigger**: Initiated involuntarily by mechanosensitive afferents responding to **esophageal distention**. This occurs if a food bolus is not completely cleared by the primary wave or if gastric contents reflux into the esophagus.
*   **Regulatory Pathway**: Mediated by both extrinsic vagovagal reflexes and the local intrinsic [[enteric nervous system]] (specifically the myenteric plexus).
*   **Mechanics**: Acts as a "clean-up" wave, continuously propelling retained material into the stomach until the esophagus is clear.
*   *Note*: If the vagus nerve is completely severed, the intrinsic myenteric plexus becomes highly excitable after several days and can independently generate strong secondary peristaltic waves to clear the esophagus.

### Sequence of Motor Events During Deglutition

| Esophageal Region | Physiological Event | Primary Mediators |
| :--- | :--- | :--- |
| **Upper Esophageal Sphincter** | Relaxes briefly to allow bolus entry, then tightly closes to prevent regurgitation. | Vagus nerve (somatic motor fibers) |
| **Body of Esophagus** | Coordinated peristaltic wave pushes the bolus aborally. | Acetylcholine, Substance P |
| **Distal Esophagus (Ahead of bolus)** | Smooth muscle relaxes to create a path of low resistance. | Nitric oxide, Vasoactive intestinal polypeptide |
| **Lower Esophageal Sphincter** | Receptive relaxation occurs simultaneously as the bolus travels down. | Nitric oxide, Vasoactive intestinal polypeptide |
| **Proximal Stomach** | Receptive and adaptive relaxation to accommodate the incoming meal. | Vagovagal reflex |

### Applied Physiology: Motility Disorders of the Esophagus

#### Achalasia Cardia
*   **Definition**: Meaning "failure to relax," it is a motor disorder characterized by the complete loss of primary peristalsis and the failure of the lower esophageal sphincter to relax during swallowing.
*   **Pathophysiology**: Caused by a congenital or acquired deficiency/degeneration of the myenteric plexus specifically at the LES. This leads to an absence of the relaxing neurotransmitters nitric oxide and vasoactive intestinal polypeptide (VIP).
*   **Clinical Presentation**: The resting tone of the LES remains abnormally high, causing food and fluid to accumulate and massively dilate the esophagus. Patients present with severe [[dysphagia]] (difficulty swallowing).
*   **Diagnostic Finding**: Barium swallow typically reveals a dilated esophageal body with a narrowed, tapering lower end (described as a "bird's beak" or "rat tail" appearance).
*   **Treatment**: Mechanical pneumatic dilation of the sphincter, surgical myotomy, or injection of [[botulinum toxin]] into the LES to block excitatory acetylcholine release.

#### Gastroesophageal Reflux Disease (GERD)
*   **Pathophysiology**: Results from an incompetent or weak lower esophageal sphincter combined with intermittent, poorly understood decreases in neural drive to the sphincter. 
*   **Clinical Presentation**: Acidic gastric contents reflux into the unprotected esophageal mucosa, causing burning retrosternal pain (heartburn) and [[esophagitis]]. 
*   **Complications**: Chronic acid exposure can lead to mucosal ulceration, stricture formation (scarring), and columnar metaplasia (a premalignant condition known as [[Barrett's esophagus]]).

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
