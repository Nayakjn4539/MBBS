---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Bone
up: 951
---

# Osteoporosis

Osteoporosis is a progressive metabolic bone disease characterized by a significant loss of bone mass and deterioration of bone microarchitecture. This condition arises when there is a relative excess of osteoclastic function over osteoblastic function, leading to the loss of both bone matrix and minerals. It leaves the bones highly fragile and susceptible to fractures.

#### Pathophysiology 
The maintenance of normal bone mass requires a delicate balance between bone formation (by [[osteoblasts]]) and bone resorption (by [[osteoclasts]]). In osteoporosis, this equilibrium is lost. 
*   **Trabecular vs. Cortical Bone:** The loss of bone mass is much more pronounced in trabecular bone (spongy bone) compared to cortical bone (compact bone) because trabecular bone is far more metabolically active and turns over more rapidly.
*   **Estrogen's Protective Role:** Normally, [[estrogen]] inhibits the secretion of inflammatory cytokines such as **IL-1, IL-6, and TNF-α**, which foster the development and activation of osteoclasts. Estrogen also stimulates the production of **TGF-β**, which promotes the apoptosis (programmed cell death) of osteoclasts. A drop in estrogen removes this protective brake, causing unrestrained bone resorption. 
*   **RANK/RANKL/OPG System:** The balance between RANKL (which stimulates osteoclast differentiation) and osteoprotegerin (OPG, a decoy receptor that inhibits RANKL) determines the extent of bone resorption. Alterations in this pathway significantly contribute to osteoporotic bone loss.

> [!warning] Diagram Alert
> Flowchart showing the mechanism of estrogen deficiency leading to increased cytokine production, enhanced osteoclast activity, and subsequent bone loss in osteoporosis

#### Causes and Risk Factors
*   **Postmenopausal State:** The primary cause of osteoporosis in women is estrogen deficiency following menopause. This leads to a rapid, superimposed loss of bone mass.
*   **Advancing Age:** Both men and women experience a steady, gradual loss of bone mass with advancing age as bone formation naturally slows down.
*   **Glucocorticoid Excess:** Conditions like [[Cushing syndrome]] or prolonged steroid therapy cause decreased bone mineralization and decreased bone mass, frequently resulting in secondary osteoporosis.
*   **Immobilization/Inactivity:** Lack of physical stress on the bones shifts the balance toward bone resorption.
*   **Calcium and Vitamin D Deficiency:** Inadequate intake or absorption limits the substrate available for bone mineralization.

#### Clinical Features
Osteoporosis is often deemed a "silent disease" until a fracture occurs. 
*   **Pathologic Fractures:** Most commonly occur in areas with a high content of trabecular bone. 
    *   *Distal forearm:* [[Colles' Fracture|Colles fracture]].
    *   *Vertebral bodies:* Crush or compression fractures.
    *   *Hip fractures:* Associated with a high mortality rate (12–20% in elderly patients) and often require prolonged, expensive care.
*   **Spinal Deformity:** Multiple vertebral compression fractures can cause a progressive loss of height and severe dorsal kyphosis, producing the characteristic **"widow's hump"** (dowager's hump).
*   **Bone Pain:** Associated with micro-fractures or structural collapse.

#### Treatment and Management 
The therapeutic goal is to arrest bone loss, improve bone density, and prevent fractures using primarily **antiresorptive** and **anabolic** agents.

| Class of Therapy | Examples/Agents | Mechanism of Action |
| :--- | :--- | :--- |
| **Hormone Replacement** | Estrogen | Restores the inhibitory effect on osteoclasts; however, its use is limited due to the increased risk of endometrial and breast cancers. |
| **SERMs** | Raloxifene | A selective estrogen receptor modulator that provides an estrogenic, antiresorptive effect on bone without stimulating breast or uterine tissues. |
| **Bisphosphonates** | Etidronate, Alendronate | Bind to hydroxyapatite in bone and strongly inhibit osteoclasts, thereby slowing bone resorption. |
| **RANKL Inhibitors** | [[Denosumab]] (Humanized antibody) | Biologic antiresorptive drug that binds to RANKL, preventing it from activating osteoclasts. Markedly improves bone density and reduces fracture risk. |
| **Hormonal Analogs** | [[Calcitonin]] (Salmon calcitonin) | A potent antiresorptive agent used therapeutically to directly inhibit osteoclastic bone resorption. |
| **Anabolic Agents** | [[Parathyroid hormone]] (PTH) | Paradoxically, when given *once a day in small, cyclical doses*, PTH stimulates osteoblasts, increases bone mineral content, and decreases the rate of new vertebral fractures. |
| **Lifestyle/Other** | Exercise, [[Calcium]], [[Vitamin D]] | Leverage cell mechanosensitivity to promote bone deposition and provide adequate substrates for mineralization. *(Note: [[Fluoride]] stimulates osteoblasts but produces brittle bone and is of little clinical value).* |

**Mnemonic to remember Osteoporosis Features:**
**O-S-T-E-O**
**O**steoclast overactivity
**S**pine, wrist, and hip fractures
**T**rabecular bone is primarily affected
**E**strogen deficiency is the main cause
**O**PG/RANKL ratio is unbalanced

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
