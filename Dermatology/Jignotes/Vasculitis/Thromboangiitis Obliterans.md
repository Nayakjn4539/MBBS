---
status: pending
tags: []
subject: Dermatology
topic: Vasculitis
up: 177
---

# Thromboangiitis Obliterans

### Thromboangiitis Obliterans (Buerger's Disease)

*(Note: While the provided sources focus heavily on the advanced treatment modalities, procedures, and emerging risk factors for this condition ``, fundamental pathophysiological and clinical presentation details included here are not from the sources, and you may want to independently verify that information.)*

#### Pathophysiology & Etiology
Thromboangiitis obliterans, commonly known as [[Thromboangiitis Obliterans|Buerger's disease]], is a non-atherosclerotic, highly inflammatory vasculitis that leads to the vaso-occlusion of small and medium-sized arteries and veins. 

*   **Primary Trigger:** It is virtually exclusive to patients with heavy exposure to tobacco. Smoking cessation is the absolute cornerstone of therapy and the only definitive way to halt disease progression ``.
*   **Emerging Risk Factors:** Recent literature signals an increasing risk of serious cardiovascular disorders, including Buerger's disease, associated with cannabis use ``.

> [!warning] Diagram Alert
> flowchart showing the stepwise management of thromboangiitis obliterans from smoking cessation to medical therapy like iloprost and surgical options like sympathectomy

#### Clinical Features
Patients generally present with signs of limb ischemia affecting the distal extremities ``. 
*(The following specific clinical signs are outside the provided sources)*:
1.  **Claudication**: Cramping pain in the calves, feet, or forearms during exercise.
2.  **Rest pain**: Severe, unremitting pain in the digits due to advanced ischemia.
3.  **Ischemic ulcers**: Progression to tissue necrosis and gangrene.
4.  **Superficial thrombophlebitis**: Migratory tender nodules along superficial veins.
5.  **[[Raynaud's phenomenon]]**: Color changes in digits upon cold exposure.

#### Management and Treatment
The treatment approach spans lifestyle modifications, pharmacotherapy, and surgical interventions. 

**1. Lifestyle Modification**
*   **Smoking cessation**: The most critical intervention. Disease activity strongly correlates with continued tobacco use. Patients must completely abstain from all forms of tobacco ``.

**2. Medical Therapy**
If symptoms persist despite smoking cessation, or to manage acute ischemic crises, the following systemic agents are utilized:
*   **Prostacyclin analogues**: Intravenous iloprost (or ilomedin) is an effective, stable analogue used to improve microcirculation, reduce ischemic pain, and promote ulcer healing ``.
*   **[[Phosphodiesterase type 5 inhibitors]]**: Agents such as sildenafil or tadalafil have been successfully used to treat the condition by promoting vasodilation ``.

**3. Surgical and Interventional Procedures**
When medical management fails or severe limb ischemia threatens digit survival, procedural interventions are considered:
*   **Thoracoscopic dorsal sympathectomy**: Utilized specifically to relieve vasospasm and improve blood flow in upper limb Buerger's disease ``.
*   **Extended endovascular recanalization**: Catheter-based techniques to open occluded vessels and restore distal perfusion ``.
*   **Spinal cord stimulation**: Used for severe pain management and microcirculatory improvement, even in patients struggling with smoking cessation ``.

**4. Advanced/Experimental Therapies**
*   **Autologous transplantation**: The transplantation of bone marrow mononuclear cells has been successfully used to induce angiogenesis and treat severe limb ischemia in patients with this condition ``.

#### Treatment Summary Table

| Intervention Category | Treatment Option | Mechanism / Indication |
| :--- | :--- | :--- |
| **Lifestyle** | Smoking cessation | Halts disease progression and prevents new ischemic lesions |
| **Pharmacological** | Iloprost | Prostacyclin analogue to improve circulation and heal ulcers |
| **Pharmacological** | Phosphodiesterase type 5 inhibitors | Promotes vasodilation in affected extremities |
| **Surgical** | Thoracoscopic dorsal sympathectomy | Relieves upper limb vasospasm and ischemic pain |
| **Surgical** | Endovascular recanalization | Re-establishes blood flow in occluded target vessels |
| **Neuromodulation** | Spinal cord stimulation | Refractory ischemic pain relief |
| **Regenerative** | Bone marrow mononuclear cells | Autologous transplant for severe limb ischemia |

#### Mnemonic to Remember Buerger's Disease
**"BUERGER"**
*   **B**lood vessels affected (small/medium veins and arteries)
*   **U**lcers and ischemia in digits
*   **E**xtremity involvement (hands and feet)
*   **R**eally must quit smoking! (Crucial step)
*   **G**angrene risk
*   **E**ndovascular recanalization & Experimental cells (bone marrow mononuclear cells)
*   **R**elax blood vessels (using Iloprost, phosphodiesterase type 5 inhibitors, or sympathectomy)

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
