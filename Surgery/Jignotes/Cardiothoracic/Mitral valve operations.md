---
status: pending
tags: []
subject: Surgery
topic: Cardiothoracic
up: 217
---

# Mitral valve operations

### **Surgical Approaches to the Mitral Valve**

Access to the mitral valve requires careful planning based on the patient's anatomy and the type of surgery (repair vs. replacement).

*   **Median Sternotomy:** The standard approach. The chest is opened via a midline incision through the sternum.
*   **Right Thoracotomy ('Mini-Mitral'):** Minimally invasive approach. Performed through the right chest wall, often used for cosmetic reasons or specific anatomical considerations.
*   **Intracardiac Access:** Once the heart is exposed, the valve is reached via:
    *   **Left Atrium (Direct):** Through the interatrial groove.
    *   **Right Atrium (Transseptal):** Incision through the right atrium followed by an incision through the interatrial septum.
    *   **Left Atrial Appendage:** Less common route.

> [!warning] Diagram Alert
> Illustration showing the different surgical incisions for mitral valve access: Median Sternotomy vs. Right Thoracotomy

---

### **Mitral Valve Repair (Valvuloplasty)**

Repair is generally preferred over replacement whenever feasible.

*   **Rationale for Repair:**
    *   Restoration of normal valve function.
    *   Preservation of the mitral apparatus leads to improved long-term left ventricular remodeling and function.
    *   Avoids the need for long-term anticoagulation associated with mechanical valves.
    *   Reduced risk of bleeding complications.

#### **Carpentier’s Functional Classification**
This system serves as a guideline for valve reconstruction by classifying mitral regurgitation based on leaflet motion.

| Type | Leaflet Motion | Pathology Example |
| :--- | :--- | :--- |
| **Type I** | Normal leaflet motion | Annular dilatation, leaflet perforation |
| **Type II** | Excessive leaflet motion | [[Mitral valve prolapse]] (chordal rupture/elongation) |
| **Type III** | Restricted leaflet motion | **IIIa:** Restricted in diastole/systole (Rheumatic)<br>**IIIb:** Restricted in systole (Ischemic/Cardiomyopathy) |

**Techniques in Repair:**
*   **Annuloplasty:** Using a ring to resize and reshape the valve annulus.
*   **Leaflet Resection:** Removing prolapsing segments (often quadrangular resection).
*   **Chordal Transfer/Replacement:** Using artificial chords (e.g., Gore-Tex) to replace ruptured ones.
*   **MitraClip (Transcatheter Edge-to-Edge Repair):** A percutaneous option where a clip is placed to grasp the leaflets, creating a double-orifice valve.

---

### **Mitral Valve Replacement (MVR)**

Replacement is indicated when the valve is too damaged for repair (e.g., severe calcific [[Heart Disease in Pregnancy#Mitral Stenosis|mitral stenosis]] or extensive destruction from [[Infective Endocarditis|endocarditis]]).

#### **Types of Prosthetic Valves**

**1. Mechanical Valves**
*   **Structure:** Made of durable materials (e.g., titanium, carbon). Modern designs are usually bileaflet tilting disks.
*   **Pros:** Extremely durable; essentially last a lifetime.
*   **Cons:** Thrombogenic. Patients require lifelong systemic anticoagulation (usually [[Warfarin Sodium|warfarin]]).
*   **Risks:** Hemorrhage (intracerebral, GI bleeds) or thrombosis (valve obstruction, emboli).

**2. Bioprosthetic (Biological) Valves**
*   **Structure:** Three semilunar leaflets with central flow.
    *   **Heterografts (Xenografts):** Porcine (pig) or Bovine (cow) pericardium. Most common.
    *   **Homografts (Allografts):** Cadaveric human valves.
    *   **Autografts:** Patient's own valve.
*   **Pros:** Lower thrombogenic risk; usually do not require lifelong anticoagulation unless there are other indications (e.g., [[atrial fibrillation]]).
*   **Cons:** Less durable than mechanical valves; prone to structural deterioration over time.

**Comparison Table: Mechanical vs. Bioprosthetic Valves**

| Feature | Mechanical Valve | Bioprosthetic Valve |
| :--- | :--- | :--- |
| **Durability** | High (Lifetime) | Limited (10-15 years) |
| **Anticoagulation** | Mandatory (Lifelong Warfarin) | Not usually required long-term |
| **Bleeding Risk** | High (due to meds) | Low |
| **Target Age** | Younger patients (<60-65) | Older patients (>65-70) |
| **Failure Mode** | Thrombosis/Pannus | Calcification/Degeneration |

> [!warning] Diagram Alert
> Drawing comparing a mechanical bileaflet valve and a stented bioprosthetic tissue valve

---

### **Management of Specific Mitral Pathologies**

#### **1. Mitral Stenosis (MS)**
*   **Etiology:** Commonly [[Rheumatic heart disease]].
*   **Percutaneous Mitral Balloon Commissurotomy (PMBC):**
    *   **Indication:** Procedure of choice for uncomplicated MS.
    *   **Criteria:** Favorable valve morphology, no left atrial clot, no/mild mitral regurgitation.
    *   **Technique:** A balloon is inflated across the stenotic valve to split the fused commissures.
*   **Surgical Options:**
    *   **Open Surgical Valvotomy:** If PMBC is not feasible.
    *   **Valve Replacement:** If the valve is heavily calcified or significant regurgitation is present.

#### **2. Mitral Regurgitation (MR)**
*   **Etiology:** Mitral valve prolapse, ischemic heart disease (papillary muscle dysfunction), infective endocarditis, rheumatic disease.
*   **Indications for Surgery:**
    *   Symptomatic severe MR.
    *   Asymptomatic severe MR with left ventricular ejection fraction (LVEF) 30-60% or LV end-systolic dimension $\ge$ 40mm.
*   **Procedure:** Mitral valve repair is strictly preferred over replacement when possible.

---

### **Intraoperative Considerations**

*   **[[Cardiopulmonary Bypass]] (CPB):** Essential for open mitral surgery. The heart is arrested with cardioplegia to provide a bloodless, motionless field.
*   **Handling the Heart:** During specific maneuvers (like lifting the heart to access the posterior aspect), care must be taken. In patients with mitral valve replacement/repair, lifting the apex with the right hand can cause **posterior ventricular rupture**.

---

### **Mnemonic**

To remember the complications of Prosthetic Valves: **"P-VALVE"**
*   **P**annus formation (tissue overgrowth)
*   **V**alve thrombosis/embolism
*   **A**nticoagulant related bleeding
*   **L**eak (Paravalvular leak)
*   **V**alve failure (structural deterioration in bioprosthetic)
*   **E**ndocarditis (Prosthetic Valve Endocarditis)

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
