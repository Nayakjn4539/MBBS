---
status: pending
tags: []
subject: Dermatology
topic: Connective Tissue Diseases
up: 150
---

# Dermatomyositis

### Definition and Pathogenesis
Dermatomyositis (DM) is a rare, idiopathic autoimmune connective tissue disease that primarily targets the skeletal muscles and the skin. It is characterized by a distinctive cutaneous eruption accompanied by proximal myopathy. 

### Clinical Features
The clinical presentation of dermatomyositis is classically divided into cutaneous and systemic manifestations.

#### Cutaneous Manifestations
The skin findings in dermatomyositis are highly distinct and often precede the muscle weakness.
*   **Gottron's papules**: Pathognomonic for the disease. These are violaceous, flat-topped papules located symmetrically over the knuckles (especially the metacarpophalangeal joints and interphalangeal joints), elbows, and knees. 
*   **[[Dermatomyositis|Heliotrope rash]]**: A striking violaceous erythema, often accompanied by puffy edema, affecting the periorbital region, particularly the upper eyelids.
*   **Shawl sign**: Symmetrical, confluent macular erythema or violaceous discoloration extending over the dorsolateral hands, forearms, arms, deltoid region, shoulders, and upper back/neck.
*   **Mechanic's hands**: Symmetrical hyperkeratosis and fissuring along the ulnar aspect of the thumb and radial aspect of the fingers. This sign is highly associated with the presence of anti-Jo-1 antibodies.
*   **Nail unit features**: Patients frequently display periungual erythema, a ragged cuticle (known as the Samitz sign), and nail fold capillary telangiectasia. 
*   **Poikiloderma**: A combination of skin atrophy, hyperpigmentation, and telangiectasia, frequently seen on the neck.
*   **[[Calcinosis cutis]]**: Hard, subcutaneous calcium deposits. This is a classic hallmark seen almost exclusively in [[juvenile dermatomyositis]].

#### Systemic Features
*   **Myositis**: Progressive, symmetrical weakness of the proximal muscles. Patients typically complain of difficulty rising from a chair or combing their hair. In long-standing, untreated cases, severe muscle contractures can develop.
*   **Gastrointestinal**: Pharyngeal muscle weakness can lead to difficulty in speech and swallowing (dysphagia). 
*   **Constitutional**: Intermittent fever, severe malaise, anorexia, and marked weight loss.

#### Associated Syndromes and Complications
*   **Malignancy**: Approximately one-third of adult patients with dermatomyositis have an underlying internal malignancy. The most frequent associations include carcinoma of the lung in males and ovarian carcinoma or [[breast carcinoma]] in females. 
*   **Antisynthetase syndrome**: A specific subset of disease characterized by the triad of mechanic's hands, non-destructive arthritis, and interstitial lung disease, strongly correlated with anti-Jo-1 antibodies. Rapidly progressive interstitial pneumonia is uniquely associated with anti-MDA5 antibodies.

---

**Mnemonic to remember the core features of Dermatomyositis:**
**"My Grandma Has Some Muscles"**
*   **M** - Mechanic's hands / Malignancy
*   **G** - Gottron's papules
*   **H** - Heliotrope rash
*   **S** - Shawl sign / Samitz sign
*   **M** - Myositis (Proximal)

---

### Diagnosis and Investigations

> [!warning] Diagram Alert
> Flowchart detailing the stepwise diagnostic workup for a patient presenting with proximal muscle weakness and heliotrope rash, leading from physical exam to serology, electromyography, and ultimately muscle/skin biopsy confirmation

The diagnosis is established through a combination of clinical criteria, biochemical markers, autoimmune serology, and histopathology.

| Investigation Modality | Key Findings in Dermatomyositis |
| :--- | :--- |
| **Muscle Enzymes** | Elevated levels of creatine phosphokinase (most specific and sensitive), serum aldolase, SGOT, SGPT, and [[Lactate dehydrogenase\|LDH]]. Elevated urinary creatine is also noted. |
| **Serology** | Antinuclear antibodies (speckled pattern) positive in 20%. Specific antibodies include anti-Jo-1 antibodies and anti-MDA5 antibodies. |
| **Electromyography (EMG)** | Shows spontaneous fibrillation, polyphasic potentials with voluntary contraction, and short duration potentials with decreased amplitude. |
| **Radiology** | [[Magnetic Resonance Imaging#Magnetic Resonance Imaging\|Magnetic resonance imaging]] (STIR sequence) localizes active disease and guides biopsy. Barium swallow may show pooling in piriform sinuses due to weak pharyngeal muscles. |
| **Skin Biopsy** | Thinning of epidermis, hydropic degeneration of the basal layer, basement membrane zone thickening, papillary dermal edema, and increased dermal mucin. Exhibits fewer vertical columns of lymphocytes than seen in Lupus. |
| **Muscle Biopsy** | Reveals lymphoid inflammation and muscle atrophy that characteristically affects the periphery of the muscle bundle (perifascicular atrophy). Best sampled from the deltoid muscle, trapezius muscle, or quadriceps muscle. |

### Differential Diagnosis
Dermatomyositis can mimic several other dermatological and systemic conditions. The primary differentials include:
*   **[[Systemic lupus erythematosus]] (SLE)**: Both can present with photosensitive facial rashes and ANA positivity. However, SLE favors the skin between the knuckles, whereas DM uniquely features Gottron's papules directly *over* the knuckles. Severe proximal muscle weakness is also rare in SLE.
*   **[[Multicentric reticulohistiocytosis]]**: Can present with DM-like cutaneous features.
*   **Drug Eruptions**: Medications such as hydroxyurea can produce an eruption that perfectly mimics dermatomyositis.
*   **[[Erysipelas]]** and **[[Angioedema]]**: Should be ruled out when acute, puffy facial erythema is present.

### Treatment and Management

#### General Measures
*   **Photoprotection**: Because the condition is highly photosensitive, strict sun avoidance and the daily use of broad-spectrum sunscreens with an SPF > 30 are essential.
*   **Screening**: Rigorous, age-appropriate cancer screening is mandatory for all adult patients to rule out paraneoplastic disease.

#### Pharmacotherapy
| Therapy Type | Agents and Indications |
| :--- | :--- |
| **Topical Therapy** | [[Corticosteroids\|Topical corticosteroids]] and topical calcineurin inhibitors are beneficial for managing localized cutaneous eruptions. |
| **Systemic Antimalarials** | Hydroxychloroquine (200-400 mg/day) is useful for skin disease, though non-life-threatening adverse cutaneous reactions to this drug occur in up to one-third of DM patients. |
| **Immunosuppressants** | [[Methotrexate]] is highly effective for treating myositis. Other indicated agents include [[azathioprine]] (safe in pregnancy), [[cyclosporine]], [[dapsone]], and [[mycophenolate mofetil]]. |
| **Advanced/Refractory Disease** | Intravenous [[Immunoglobulins\|immunoglobulin]] (IVIG), [[rituximab]], and plasmapheresis are utilized for severe, refractory cases. |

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
