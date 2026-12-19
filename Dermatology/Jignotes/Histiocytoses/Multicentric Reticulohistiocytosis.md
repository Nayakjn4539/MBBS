---
status: pending
tags: []
subject: Dermatology
topic: Histiocytoses
up: 306
---

# Multicentric Reticulohistiocytosis

### Multicentric Reticulohistiocytosis (MRH)

**Multicentric reticulohistiocytosis (MRH)** is a rare, systemic histiocytosis characterized by the progressive proliferation of lipid-laden [[macrophages]] in the skin, mucous membranes, and internal organs, accompanied by a prominent, rapidly destructive arthropathy.

#### Clinical Features
The clinical presentation of multicentric reticulohistiocytosis is classically divided into osteoarticular manifestations, mucocutaneous lesions, and systemic symptoms. 

##### 1. Osteoarticular Changes
The joint disease is the most important and debilitating aspect of MRH. It bears a striking clinical resemblance to[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]] and psoriatic arthritis.
* **Pattern:** Inflammatory, symmetric, polyarticular [[arthritis]].
* **Joints Involved:** Hands, knees, shoulders, wrists, hips, ankles, elbows, feet, and the spine.
* **Key Deformity:** The arthritis is rapidly destructive and mutilating, causing aggressive absorption and telescopic shortening of the phalanges and digits. This pathognomonic deformity is termed ***doigts en lorgnette*** (opera-glass fingers).
* **Progression:** In earlier historical reports, at least 50% of cases developed arthritis mutilans, but with modern interventions, this has been reduced to about 11%. While the active disease process may eventually burn out, the joint destruction is permanent and causes severe disability.
* **Laboratory Marker:** The rheumatoid factor is typically negative. 

##### 2. Mucocutaneous Manifestations
* **Oral/Mucosal:** Lesions are most common on the lips and [[tongue]]. Other sites of involvement include the gingiva, palate, buccal mucosa, [[nasopharynx]], [[larynx]], and [[sclera]].
* **Gastrointestinal Tract:** Extension of lesions into the esophagus can lead to severe [[dysphagia]].
* **Associated Cutaneous Findings:** One-third of patients present with [[hypercholesterolemia]] and xanthelasma. The condition can occasionally masquerade as [[dermatomyositis]] due to prominent cutaneous lesions paired with proximal muscle weakness.

##### 3. Systemic and Constitutional Involvement
Approximately one-third of patients experience weight loss and [[fever]]. The disease can infiltrate multiple internal organ systems:
* **Cardiovascular:** Infiltration of the myocardium and pericardium. *Note: Myocardial involvement can be fatal.*
* **Pulmonary:** Lungs and pleura. This may present as usual interstitial pneumonia or manifest typical MRH cells in pulmonary lesions.
* **Other Organs:** Bone, muscle, [[lymph nodes]], liver, and stomach.

#### Histopathology and Immunophenotype
The infiltrating cells found in both the skin and the joints are morphologically and immunophenotypically identical.

> [!warning] Diagram Alert
> Histopathological slide showing dermis infiltrated by ground-glass giant cells separated from the epidermis by a grenz zone

* **Architecture:** The skin lesions are typically centered in the middermis and tend to occupy much or all of the dermis. The overlying [[epidermis]] is often thinned but is classically separated from the dermal inflammatory process by a narrow zone of normal, spared collagen known as the **grenz zone**.
* **Cytology:** The infiltrate is composed of mononuclear and multinucleate [[monocytes]] and macrophages.
    * **Characteristic Cells:** The hallmark giant cells exhibit abundant, smooth or slightly granular, eosinophilic or amphophilic **"ground-glass" [[cytoplasm]]**.
    * The cytoplasm is characteristically darker in the center than at the cellular periphery. 
* **Inflammatory Background:** A polymorphous infiltrate composed of [[lymphocytes]], [[Leukocyte Classification#Neutrophils|neutrophils]], [[Neutrophil Structure and Function|eosinophils]], and plasma cells is typically scattered within the lesions.

**Staining and Immunohistochemistry Profile:**

| Stain / Marker | Result in MRH | Significance / Notes |
| :--- | :--- | :--- |
| **Periodic acid-Schiff stain (PAS)** | Positive | Highlights the ground-glass cytoplasm; remains positive after diastase digestion |
| **CD68** | Positive | Confirms monocyte/macrophage lineage |
| **CD163** | Positive | Highly specific macrophage marker |
| **[[Clinical Aspects of Neoplasia\|Vimentin]]** | Positive | Mesenchymal marker |
| **Tartrate-resistant acid phosphatase (TRAP)** | Positive | Specific marker for [[osteoclasts]] |
| **Cathepsin K** | Positive | Specific marker for osteoclasts |

#### Pathophysiology and Disease Course
The positive staining for TRAP and Cathepsin K indicates that the macrophage cells in MRH behave identically to osteoclasts. This directly explains the aggressive, rapidly destructive resorption of bone leading to arthritis mutilans.
* **Course:** The clinical course varies significantly. In many cases, there is complete involution (burnout) of the active disease after approximately 8 years. However, the osteoarticular destruction incurred during the active phase is permanent.

#### Treatment and Management
Because the disease cells express osteoclast markers, therapies that target osteoclast activity or aggressively suppress systemic inflammation are standard.
* **[[Bisphosphonates]]:** (e.g., alendronate, intravenous zoledronate) Highly effective because they induce apoptosis of osteoclasts and are actively taken up by cells of the reticuloendothelial system.
* **Immunosuppressants/DMARDs:** Low-dose [[methotrexate]], [[azathioprine]], and leflunomide have shown prolonged response in some patients.
* **Biologics:** Anti-TNF agents such as [[infliximab]] and [[etanercept]] have been successfully utilized for severe, refractory cases to alleviate the polyarticular syndrome.

> **Mnemonic for Multicentric Reticulohistiocytosis:**
> **OPERA**
> **O**pera-glass fingers (*doigts en lorgnette*)
> **P**olyarticular, symmetric destructive arthritis
> **E**osinophilic "ground-glass" giant cells
> **R**heumatoid factor usually negative
> **A**cid phosphatase (TRAP) positive (osteoclast-like cells)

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
