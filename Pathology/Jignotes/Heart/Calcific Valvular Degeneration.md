---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 415
---

# Calcific Valvular Degeneration

Calcific Valvular Degeneration represents one of the most common cardiac pathologies, characterized by the deposition of calcium salts on the heart valves. It is primarily a consequence of long-term repetitive mechanical stress and aging. 

*(Note: While the foundational concepts of dystrophic calcification, bicuspid valves, and early inflammation are derived from the provided texts, specific epidemiological age brackets detailed below are standard medical knowledge provided to enhance exam readiness and should be independently verified).*

#### 1. Pathogenesis and Basic Principles
The continuous movement and deformation of heart valves over millions of cardiac cycles lead to structural wear and tear. 
*   **Dystrophic Calcification**: The fundamental pathologic process is dystrophic calcification, which selectively occurs in aging or previously damaged heart valves despite normal serum calcium levels.
*   **Inflammatory Component**: The process is not entirely passive. Evidence indicates that early inflammatory stages (similar to those seen in atherosclerosis) and matrix remodeling play a crucial role in initiating and propagating the calcification process.

> [!warning] Diagram Alert
> flowchart showing the progression of repetitive mechanical stress and early valvular inflammation leading to dystrophic calcification and eventual clinical stenosis

#### 2. Calcific Aortic Stenosis
This is the most common clinically significant form of Calcific Valvular Degeneration. It gradually narrows the valve orifice, increasing the afterload on the left ventricle and leading to left ventricular hypertrophy.

**Major Etiologies:**
1.  **Senile (Degenerative) Calcification**: Occurs in previously normal, trileaflet aortic valves simply due to advanced age (typically manifesting in patients >70 years old).
2.  **Bicuspid Aortic Valve**: A congenital anomaly where the aortic valve has only two functional cusps instead of three. This altered anatomy causes turbulent flow and significantly accelerated mechanical stress, predisposing the patient to early calcified aortic stenosis (typically manifesting in patients 50–60 years old).

**Morphology:**
*   **Gross Appearance**: Characterized by rigid, heaped-up, nodular calcified masses on the outflow (ventricular) surface of the aortic valve cusps.
*   **Key Distinguishing Feature**: In calcific degeneration, **commissural fusion is typically absent**. This is a high-yield exam point to differentiate it from the "fish mouth" stenosis with commissural fusion seen in chronic [[Rheumatic Heart Disease]].

#### 3. [[Mitral Annular Calcification]]
This involves degenerative calcification specifically affecting the fibrous ring (annulus) of the mitral valve.

*   **Morphology**: Appears as irregular, stony hard, sometimes ulcerated nodules located at the base of the mitral valve leaflets.
*   **Clinical Significance**: 
    *   Often an asymptomatic, incidental finding on echocardiography or autopsy.
    *   Can occasionally interfere with systolic contraction of the mitral ring, leading to mild mitral regurgitation.
    *   May serve as a nidus for thrombus formation or [[Infective Endocarditis]].
    *   If extensive, the calcification can impinge on the AV conduction system, causing arrhythmias or heart block.

#### 4. Clinical Features and Complications
*   **Cardiac Hypertrophy**: The obstruction of outflow in Calcific Aortic Stenosis creates a pressure overload, leading to concentric left ventricular hypertrophy.
*   **Angina Pectoris**: Increased myocardial mass demands more oxygen, often leading to exertional angina even in the absence of coronary artery atherosclerosis.
*   **Syncope**: Fixed cardiac output cannot rise sufficiently to meet exertional demands, leading to poor cerebral perfusion.
*   **Heart Failure**: Eventual decompensation of the hypertrophied myocardium results in [[Heart failure|congestive heart failure]].

#### Table: Distinguishing Causes of Aortic Stenosis

| Feature | Calcific Aortic Stenosis | Rheumatic Aortic Stenosis |
| :--- | :--- | :--- |
| **Primary Mechanism** | Dystrophic calcification from mechanical stress | Autoimmune inflammation (post-streptococcal) |
| **Commissural Fusion** | **Absent** | **Present** ("fish-mouth" deformity) |
| **Concurrent Valve Lesions** | Usually isolated to the aortic valve | Almost always associated with mitral valve disease |
| **Typical Age of Onset** | Elderly (senile) or Middle-aged (bicuspid) | Younger patients |

#### Helpful Mnemonic
To remember the top causes of **Aortic Stenosis**, remember **CAB**:
*   **C**alcific (Senile/Aging)
*   **A**nomaly (Bicuspid Aortic Valve)
*   **B**acterial/Inflammatory (Rheumatic Heart Disease)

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
