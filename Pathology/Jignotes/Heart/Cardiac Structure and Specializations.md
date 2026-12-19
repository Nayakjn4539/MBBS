---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 389
---

# Cardiac Structure and Specializations

### Normal Cardiac Structure and Dimensions

The human heart is a highly efficient muscular pump responsible for maintaining optimal circulation, beating over 40 million times a year and propelling more than 7500 L of blood daily. 

*   **Average Weight**: 300-350 gm (Adult Male) | 250-300 gm (Adult Female)
*   **Chambers**: Four chambers comprising a right atrium and left atrium (situated superiorly), and a right ventricle and left ventricle (larger chambers situated inferiorly).
*   **Septa**: The atria are separated by a thin interatrial septum, while the ventricles are divided by a thick muscular interventricular septum.

> [!warning] Diagram Alert
> Diagram showing the cross-section of the human heart, depicting the four chambers, valves, major blood vessels, and the flow of blood through the pulmonary and systemic circuits

#### Blood Flow Pathway
The movement of blood follows a precise, sequential pathway through the cardiovascular tree:
1.  **Deoxygenated blood** enters from systemic circulation â†’ Right atrium â†’ Right ventricle â†’ Pulmonary arteries â†’ Lungs
2.  **Oxygenated blood** returns â†’ Pulmonary veins â†’ Left atrium â†’ Left ventricle â†’ Aorta â†’ Systemic arterial supply

### Cardiac Specializations

#### 1. The Myocardium (Cardiac Muscle)
The myocardium acts as a functional syncytium of branching, anastomosing, and transversely striated muscle fibres arranged in a parallel fashion. 
*   **[[Intercalated Discs]]**: Apposed cell membranes of individual cardiac myocytes that act as tight junctions. They allow free transport of ions and rapid transmission of action potentials.
*   **Organelles**: Rich in [[mitochondria]] (providing large amounts of ATP for continuous contraction) and an abundant [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]].
*   **Contractile Units**: The fibres are divided into sarcomeres (the structural and functional subunits of contraction).
    *   **A-band**: Central, dark band composed of thick myosin filaments.
    *   **I-band**: Light flanking bands composed of thin actin filaments.

**Ventricular Architectural Differences**
| Feature | Left Ventricle | Right Ventricle |
| :--- | :--- | :--- |
| **Wall Thickness** | 1.3 to 1.5 cm | 0.3 to 0.5 cm |
| **Muscle Orientation** | Spiral circumferential orientation | Less structured organization |
| **Contraction Force** | Generates vigorous, coordinated waves from apex to base | Generates less robust contractile forces |

**Endocrine Function of the Myocardium**
The heart functions as an endocrine organ by releasing protein hormones in response to increased myocardial stretch:
*   **Atrial cardiomyocytes**: Contain storage granules releasing [[atrial natriuretic peptide]] (ANP).
*   **Ventricular myocytes**: Contain B-type natriuretic peptide (BNP).
*   *Action*: Both promote arterial vasodilation and stimulate renal salt and water elimination (natriuresis and diuresis).

#### 2. The Heart Valves
The cardiac valves (tricuspid, mitral, pulmonary, aortic) are highly specialized to ensure unidirectional blood flow.
*   **Nutrition**: Leaflets and cusps are thin enough to be nourished primarily by diffusion from the surrounding blood.
*   **Vascularity**: Scant blood vessels are limited only to the proximal portion of the valve.
*   **Transplant Advantage**: Valve endothelium completely lacks ABO antigens and [[histocompatibility antigens]]. This unique specialization allows cryopreserved valvular tissues to be transplanted with relative impunity and without rejection.

#### 3. The Conduction System
Coordinated contraction relies on electrical impulses generated and propagated by specialized Purkinje fibres (which contain some contractile myofilaments).

**Components of the Conduction Pathway:**
1.  **Sinoatrial node (SA node)**: Located in the posterior wall of the right atrium near the superior vena cava. Acts as the cardiac pacemaker, determining the heart rate.
2.  **Atrioventricular bundle**: Conducts the impulse from the SA node to the AV node.
3.  **Atrioventricular node (AV node)**: Located on the top of the interventricular septum.
4.  **Bundle of His**: Extends through the interventricular septum and arborizes into the right and left bundle branches within the ventricular walls.

> **Mnemonic for Conduction Pathway:** 
> **S**ome **A**thletes **B**eat **P**ersonal records!
> **S** = Sinoatrial node
> **A** = Atrioventricular node
> **B** = Bundle of His
> **P** = Purkinje fibres

**Modifiers of Conduction:**
The electrical impulses are highly sensitive to:
*   Neural inputs (e.g., vagal stimulation)
*   Extrinsic adrenergic agents (e.g., circulating adrenaline)
*   [[Hypoxia]]
*   Potassium concentration (e.g., [[hyperkalemia]] can completely block signal transmission)

#### 4. Regulatory Proteins of Contraction
The cyclical contraction and relaxation of myocardial fibres depend on the response of specific regulatory proteins to calcium ions. These overlie the actin filaments:

| Protein | Function / Characteristics |
| :--- | :--- |
| **[[Tropomyosin]]** | Twisted rod-like protein overlying actin filaments. |
| **Troponin-I** | Inhibitory component; blocks myosin binding sites on actin. |
| **Troponin-T** | Binds the troponin complex to tropomyosin. |
| **Troponin-C** | Contains the binding sites for calcium ions to initiate contraction. |

#### 5. The Pericardium
The protective sac enclosing the heart, structurally specialized for lubrication and shock absorption.
*   **Visceral pericardium** (epicardium): The inner layer closely apposed to the heart muscle.
*   **Parietal pericardium**: The outer fibrous sac.
*   **Pericardial cavity**: The narrow space between the two layers, lined by mesothelial cells. Normally contains 10-30 ml of clear, watery serous fluid.

#### 6. Blood Supply
*   **Coronary arteries**: Supply the metabolic and oxygen demands of the active myocardium.
*   **Coronary veins**: Run parallel to major arteries to collect deoxygenated blood after cellular needs are met, ultimately draining into the coronary sinus.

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
