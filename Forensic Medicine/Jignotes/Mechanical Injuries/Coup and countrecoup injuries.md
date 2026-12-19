---
status: pending
tags: []
subject: Forensic Medicine
topic: Mechanical Injuries
up: 88
---

# Coup and countrecoup injuries

### Coup and Contrecoup Injuries

These terms describe the pattern of brain injury (specifically cerebral contusions) in relation to the point of impact on the head. They are fundamental concepts in **Forensic Traumatology** and **Neurotrauma** for understanding the mechanics of head injuries.

#### 1. Definitions
*   **Coup Injury:** A brain lesion (contusion/laceration) occurring at the **site of impact**.
*   **Contrecoup Injury:** A brain lesion occurring at the **opposite pole** of the brain, directly opposite to the site of impact.

#### 2. Mechanism of Production
The occurrence of these injuries depends heavily on whether the head was **stationary** or **in motion** at the time of impact.

| Feature | Coup Injury | Contrecoup Injury |
| :--- | :--- | :--- |
| **Mechanism** | **Acceleration Injury** (or Impression) | **Deceleration Injury** |
| **Scenario** | **Moving Object $\rightarrow$ Fixed Head**<br>(e.g., A hammer striking a stationary head) | **Moving Head $\rightarrow$ Fixed Object**<br>(e.g., A person falling and striking their head on the ground) |
| **Physics** | The skull is deformed inwards at the point of impact, compressing the underlying brain tissue against the bone. | When the moving head stops suddenly, the brain continues to move (inertia) and hits the inner surface of the skull opposite the impact, or tears due to negative pressure (cavitation) as it pulls away. |
| **Common Outcome** | **Extradural Hemorrhage (EDH)** is typically a coup injury.<br>Contusion at the impact site. | **Contusions** (bruising) of the brain surface.<br>Lacerations of brain tissue. |

#### 3. Injury Patterns and Locations

**A. Impact on the Back of Head (Occiput)**
*   **Mechanism:** Usually a fall (Moving head $\rightarrow$ Fixed ground).
*   **Result:** **Contrecoup injuries** are prominent.
*   **Findings:** Severe contusions are seen on the **Frontal** and **Temporal poles** (opposite side), while the occipital lobes (coup site) may show minimal or no injury.
*   *Why?* The inner surface of the occipital bone is smooth (tentorium cerebelli is flexible), causing less damage at the coup site. The anterior cranial fossa and middle cranial fossa floors have rough bony ridges (orbital plates, sphenoid wings) which tear the brain as it slides forward during deceleration, causing severe contrecoup injuries.

**B. Impact on the Front of Head (Forehead)**
*   **Mechanism:** Can be a blow or a fall.
*   **Result:** **Coup injuries** are prominent.
*   **Findings:** Contusions are seen on the **Frontal lobes** (coup site). Contrecoup injuries (occipital lobes) are rare.
*   *Why?* The smooth surface of the occipital bone causes minimal damage to the rebounding brain.

**C. Impact on the Side of Head (Parietal/Temporal)**
*   **Result:** Can produce **Coup** or **Contrecoup** injuries, or both.

> [!warning] Diagram Alert
> mechanism of coup and contrecoup injuries showing brain movement inside the skull

#### 4. Medicolegal Importance
This concept is vital for reconstructing the crime scene and determining the **Manner of Injury**:

1.  **Differentiation of Falls vs Blows:**
    *   **Fall:** Often results in severe **Contrecoup** lesions (e.g., a fall on the back of the head causes frontal lobe contusions).
    *   **Blow (Assault):** Often results in **Coup** lesions (e.g., a blow to the head with a stick causes contusion/fracture at the impact site).
2.  **Determining the Direction of Force:** The alignment of coup and contrecoup lesions helps trace the trajectory of the force applied.
3.  **Extradural Hemorrhage (EDH):** Almost always a **Coup** lesion (at the site of fracture/impact).
4.  **Subdural Hemorrhage (SDH):** Often associated with **Contrecoup** mechanics (tearing of bridging veins due to brain lag).

#### 5. Variations
*   **Intermediary Coup:** Lesions occurring in the deeper substances of the brain, between the coup and contrecoup sites.
*   **Fracture Contusions:** Contusions caused directly by the in-driving of a depressed skull fracture (a type of Coup injury).
*   **Gliding Contusions:** Focal haemorrhages in the cerebral white matter due to shearing strain (diffuse axonal injury).

#### 6. Visceral Coup-Contrecoup
While primarily described in the brain, this phenomenon is not exclusive to the head. The same mechanism of deceleration injury can cause damage to solid abdominal organs.
*   **Liver:** Coup and contrecoup contusions/lacerations.
*   **Lungs:** Pulmonary contusions.
*   **Spleen:** Capsular tears or parenchymal disruption.

#### Mnemonics
*   **"Moving Object = Messy Origin"** (Moving object hits head $\rightarrow$ injury at Origin/Impact site = **Coup**).
*   **"Moving Head = Messy Opposite"** (Moving head hits floor $\rightarrow$ injury at Opposite side = **Contrecoup**).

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
