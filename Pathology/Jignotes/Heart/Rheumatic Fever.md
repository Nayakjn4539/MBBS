---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 420
---

# Rheumatic Fever

### Rheumatic Fever and Rheumatic Heart Disease

Rheumatic Fever (RF) is an acute, immunologically mediated, multisystem inflammatory disease that classically occurs a few weeks (usually 2 to 3 weeks) following an episode of [[streptococcal pharyngitis]]. It primarily affects children between the ages of 5 to 15 years. The chronic stage of the disease, known as [[Rheumatic Heart Disease]] (RHD), manifests as fibrotic valvular deformities and is a major long-term consequence of the initial systemic inflammation.

#### Etiopathogenesis
*   **Causative Organism:** Infection by Group A beta-hemolytic streptococci.
*   **Mechanism:** Tissue damage is not caused by direct bacterial infection but is driven by molecular mimicry.
*   The bacterial M protein and other streptococcal antigens bear structural similarities to human tissue proteins. 
*   This similarity tricks the host immune system. Antistreptococcal antibodies and CD4+ T cells mistakenly cross-react with normal host proteins, particularly cardiac proteins, leading to severe autoimmune damage.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Rheumatic Fever starting from streptococcal pharyngitis, showing molecular mimicry, immune cross-reactivity, and leading to acute pancarditis and chronic fibrotic valvular stenosis

#### Clinical Features & Diagnosis (Jones Criteria)
The diagnosis of Rheumatic Fever relies on the revised Jones criteria. For a positive diagnosis, there must be supportive evidence of a preceding streptococcal infection (such as a positive throat culture or elevated antistreptolysin O / [[Rheumatic Fever|ASO titer]]) combined with either **TWO Major Criteria** OR **ONE Major and TWO Minor Criteria**.

**Funny & Easy to Remember Mnemonic for Major Criteria: "JONES"**
*   **J** – **J**oints (Migratory polyarthritis typically involving large joints).
*   **O** – (Looks like a heart) – Carditis / Pancarditis (Inflammation of the heart).
*   **N** – **N**odules (Painless subcutaneous nodules commonly on extensor surfaces).
*   **E** – **E**rythema marginatum (A skin rash featuring erythematous macules with a clear center and serpiginous margins).
*   **S** – **S**ydenham chorea (Neurological disorder presenting with involuntary, purposeless movements, also known as Saint Vitus' Dance).

**Minor Criteria:**
*   **Clinical:** [[Fever]], Arthralgia.
*   **Laboratory:** Elevated ESR (ESR), positive [[C-Reactive Protein#C-Reactive Protein|C-reactive protein]] (CRP), leucocytosis.
*   **ECG Findings:** Prolonged [[PR interval]] (first-degree A-V block).

#### Pathology of Acute Rheumatic Heart Disease (Acute RHD)
Acute RF affects all three layers of the heart, resulting in pancarditis ([[myocarditis]], [[Infective Endocarditis|endocarditis]], and [[pericarditis]]).

*   **Rheumatic Myocarditis:**
    *   The pathognomonic hallmark is the presence of distinctive focal inflammatory nodules called Aschoff bodies scattered in the myocardial interstitium.
    *   These granuloma-like lesions feature a central zone of fibrinoid necrosis.
    *   The necrotic center is surrounded by [[T lymphocytes]], plasma cells, and specialized plump activated macrophages called Anitschkow cells (or cardiac histiocytes).
    *   **Anitschkow cells** have abundant cytoplasm and unique nuclei where the chromatin condenses into a central, wavy ribbon. Longitudinally, they look like caterpillar cells, while in cross-section, they resemble an "owl's eye". Multinucleated variants of these are called Aschoff cells.
*   **Rheumatic Endocarditis (Valvulitis):**
    *   Features local fibrinoid necrosis within the valve cusps and chordae tendineae.
    *   Small (1-3 mm), multiple, warty vegetations (verrucae) form strictly along the lines of closure of the valve leaflets.
    *   These vegetations are sterile, firm, and composed of [[Coagulation Cascade)|fibrin]] and platelet thrombi.
    *   Inflammation and regurgitant jets can induce irregular subendocardial thickenings known as MacCallum plaques, most often seen in the left atrium.
*   **Rheumatic Pericarditis:**
    *   Manifests as a fibrinous or serofibrinous exudate over the heart surface, famously known as "bread and butter pericarditis".

#### Pathology of Chronic Rheumatic Heart Disease
Chronic RHD is the long-term consequence of healing and organization of acute inflammation, culminating in dense scarring and permanent valvular dysfunction. 

| Feature | Characteristics |
| :--- | :--- |
| **Valve Thickening** | Diffuse fibrocollagenous thickening and calcification of the valve cusps or leaflets. |
| **Commissural Fusion** | Leaflets fuse at their lateral edges, severely narrowing the valve opening. |
| **Chordae Tendineae** | Become thickened, shortened, and fused, tethering the leaflets down. |
| **Classic Appearance** | The severely scarred, rigid mitral valve takes on a classic "fish mouth stenosis" or "button hole stenosis" shape. |

**Frequency of Valve Involvement in Chronic RHD:**
1.  **Mitral valve alone:** Most common (approx. 37% of cases).
2.  **Mitral valve + Aortic valve:** Second most common (approx. 27% of cases).
*(Note: The tricuspid valve is infrequently involved, and the pulmonary valve is rarely affected).*

#### Extracardiac Lesions
*   **Subcutaneous nodules:** Histologically, these mirror the giant Aschoff bodies seen in the heart. They contain a central zone of fibrinoid necrosis surrounded by a palisade of histiocytes and [[Scleroderma|fibroblasts]].
*   **Joints:** Display acute exudative inflammation within the synovial membrane, mediating the classic migratory polyarthritis.
*   **Skin:** The rash of Erythema marginatum features distinct hyperemia and a mild perivascular mononuclear infiltrate.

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
