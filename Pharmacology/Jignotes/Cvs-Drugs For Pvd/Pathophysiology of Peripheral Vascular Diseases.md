---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Drugs For Pvd
up: 620
---

# Pathophysiology of Peripheral Vascular Diseases

### Classification of Peripheral Vascular Diseases (PVD)

Peripheral vascular diseases (PVDs) encompass a group of disorders characterized by altered blood flow in the peripheral circulation (outside the heart and brain). Pathophysiologically, they are primarily categorized into two major classes based on the underlying mechanism of blood vessel compromise:

1. **Occlusive peripheral vascular diseases** (Structural blockage)
2. **Vasospastic peripheral vascular diseases** (Functional narrowing)
3. **Mixed etiology** (Combined structural and functional compromise)

---

### 1. Occlusive Peripheral Vascular Disease

In occlusive disease, there is a physical, structural reduction in the lumen of the blood vessels. 

#### A. [[Atherosclerosis]] (Arteriosclerotic Vascular Insufficiency)
*   **Endothelial Injury:** The pathophysiology begins with damage to the [[Mechanisms maintining Fluidity of Blood|endothelial cells]] lining the peripheral arteries (especially in the lower extremities) due to risk factors like [[Systemic hypertension\|hypertension]], [[diabetes mellitus]], and hyperlipidaemia.
*   **Plaque Formation:** Lipid deposition and chronic [[inflammation]] lead to the formation of atherosclerotic plaques within the arterial intima. 
*   **Haemodynamic Alteration:** Because blood flow is proportional to the fourth power of the artery’s luminal radius, even minor progressive decreases in vessel radius dramatically impair peripheral blood flow.
*   **Supply-Demand Mismatch:** During physical activity, the skeletal muscles demand more oxygen. The occluded arteries cannot increase blood flow to meet this demand, leading to muscle ischaemia. 
*   **Clinical Consequence:** This manifests as intermittent claudication (pain in the legs upon walking that is relieved by rest). Complete occlusion or thrombosis can lead to ischaemic leg ulcers or [[gangrene]].

#### B. [[Thromboangiitis Obliterans|Buerger's disease]] (Thromboangiitis Obliterans)
*   **Inflammatory Occlusion:** This is a non-atherosclerotic, highly inflammatory, and thrombotic disease affecting small and medium-sized arteries and veins of the limbs.
*   **Role of Toxins:** It is strongly triggered and perpetuated by tobacco smoking. The exact mechanism involves an immunological reaction to tobacco components leading to panarteritis and resulting in vascular occlusion and intermittent claudication.

---

### 2. Vasospastic Peripheral Vascular Disease

Vasospastic diseases are functional disorders where structurally normal (or near-normal) blood vessels undergo inappropriate and reversible spasms.

#### [[Raynaud's phenomenon]] and Raynaud's disease
*   **Pathological Vasoconstriction:** Involves episodic, intense vasospasm of the arterioles, primarily in the fingers and toes.
*   **Trigger Mechanisms:** Spasms are typically precipitated by exposure to cold temperatures or emotional stress. 
*   **Receptor/Smooth Muscle Dysfunction:** The contractile state of the vascular smooth muscle is regulated by local mediators, endothelial cells, and the [[Autonomic Nervous System|sympathetic nervous system]]. In Raynaud's, there is an exaggerated sympathetic reflex (alpha-adrenergic hyperactivity) or increased sensitivity of local smooth muscle to vasoconstrictors, leading to abnormal calcium influx and excessive smooth muscle contraction.
*   **Triphasic Color Change:** 
    1.  *Ischaemic phase:* Intense vasospasm leads to cessation of blood flow and blanching (**White**).
    2.  *Hypoxic phase:* Deoxygenation of static blood causes cyanosis (**Blue**).
    3.  *Hyperaemic phase:* Relief of spasm causes reactive hyperaemia (**Red**).
*   **Secondary Associations:** While Raynaud's disease is idiopathic, Raynaud's phenomenon can be secondary to [[Dermatological Signs#Connective Tissue Diseases|connective tissue diseases]] such as [[systemic sclerosis]] (scleroderma) or [[systemic lupus erythematosus]]. 
*   *Note on Treatment Considerations:* Because of the heightened sympathetic tone, beta-adrenoceptor antagonists are contraindicated as they can worsen the vasospasm by leaving alpha-receptor mediated vasoconstriction unopposed. 

> **Mnemonic:** To remember the sequence of color changes in Raynaud's phenomenon, think of **WBR** (like the order of the American flag reversed, or simply **W**inter **B**rings **R**aynaud's):
> *   **W**hite (Blanching/Ischaemia)
> *   **B**lue (Cyanosis/Hypoxia)
> *   **R**ed (Reactive Hyperaemia/Reperfusion)

---

### 3. Mixed and Other Etiologies

#### Diabetic vascular insufficiency
*   **Accelerated Atherosclerosis:** Diabetes accelerates macrovascular atherosclerosis due to prolonged hyperglycaemia, [[oxidative stress]], and glycation end-products.
*   **Microvascular Disease:** Capillary basement membrane thickening impairs oxygen diffusion to tissues.
*   **Neuropathic Contribution:** Concurrent autonomic neuropathy impairs normal vascular reflexes, preventing appropriate vasodilation and worsening tissue ischaemia, leading to non-healing ischaemic leg ulcers and a high risk of amputation. 

> [!warning] Diagram Alert
> flowchart showing the pathophysiological progression of peripheral vascular disease from endothelial injury to tissue ischemia and gangrene

---

### Pathophysiological Comparison Summary

| Feature | Occlusive PVD | Vasospastic PVD |
| :--- | :--- | :--- |
| **Primary Defect** | Structural narrowing (e.g., plaque, thrombus) | Functional abnormal smooth muscle contraction |
| **Common Examples** | Atherosclerosis, Buerger's disease | Raynaud's phenomenon |
| **Primary Trigger** | Chronic endothelial injury, lipids, smoking | Cold exposure, emotional stress |
| **Reversibility** | Largely irreversible without intervention | Reversible (episodic) |
| **Classic Symptom** | Intermittent claudication, resting pain | Triphasic color change (White -> Blue -> Red) |
| **Tissue Consequence** | Chronic ischaemia, gangrene, ulcers | Acute transient hypoxia, severe cases may ulcerate |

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
