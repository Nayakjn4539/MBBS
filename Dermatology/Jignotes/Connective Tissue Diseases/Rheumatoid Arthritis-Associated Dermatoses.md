---
status: pending
tags: []
subject: Dermatology
topic: Connective Tissue Diseases
up: 156
---

# Rheumatoid Arthritis-Associated Dermatoses

[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]] (RA) is a chronic, systemic autoimmune disease that frequently presents with a variety of extra-articular manifestations. The skin is commonly involved, and the cutaneous findings range from benign, asymptomatic nodules to severe, life-threatening vasculitic ulcers. 

#### Rheumatoid Nodules
Rheumatoid nodules are the most common cutaneous manifestation of rheumatoid arthritis, occurring in 20% to 30% of seropositive patients.
*   **Clinical Presentation:** They present as painless, firm, skin-colored, and marble-like subcutaneous nodules. Some lesions may exhibit a yellow color, which is known as the pseudoxanthomatous variant.
*   **Sites of Predilection:** Typically found over bony prominences and pressure points. The most frequent location is the extensor surface of the forearm, just below the elbow along the ulnar border. They can also occur on the dorsal hands, knees, and other articular capsules.
*   **Clinical Significance:** Their presence strongly correlates with a rapid progression of the disease, greater overall disease severity, and high rheumatoid factor positivity. While usually asymptomatic, these nodules can occasionally ulcerate or become infected.

#### Rheumatoid Vasculitis
Rheumatoid vasculitis is a severe complication affecting the small and medium-sized vessels, indicating advanced and aggressive systemic disease.
*   **Digital Infarcts:** Patients frequently present with tiny finger-tip infarcts secondary to microvascular occlusion.
*   **Purpura and Ulceration:** Palpable purpura and deep, punched-out vasculitic ulcers frequently occur on the lower extremities. 
*   **Livedo Reticularis:** A persistent, net-like, violaceous macular erythema of the skin can develop due to vascular inflammation and reduced blood flow.

#### Neutrophilic and Granulomatous Dermatoses
Patients with rheumatoid arthritis can develop a spectrum of reactive inflammatory skin conditions characterized by the influx of neutrophils or the formation of granulomas.
*   **Rheumatoid neutrophilic dermatosis:** Typically presents as persistent urticarial plaques and papules that strongly resemble [[Sweet syndrome]].
*   **Palisaded neutrophilic and granulomatous dermatitis:** Presents with umbilicated papules, nodules, or linear bands, often symmetrically distributed over the extensor surfaces of the limbs. 
*   **Interstitial granulomatous dermatitis:** Characterized by linear, cord-like indurated plaques (the "rope sign") typically found on the lateral trunk.
*   **[[Adnexal Tumours|Pyoderma gangrenosum]]:** Though more classically associated with [[inflammatory bowel disease]], it is also seen in RA. It begins as a pustule or nodule that rapidly expands into a painful ulcer with a purplish, undermined border.

#### Juvenile Rheumatoid Arthritis / Still's Disease
In children and young adults, [[juvenile idiopathic arthritis]] (specifically the subset known as Still's disease) has a characteristic cutaneous presentation.
*   **Morphology:** It presents with an evanescent (transient), nonpruritic, salmon-pink macular eruption or papular eruption.
*   **Distribution:** Favors the trunk and proximal extremities.
*   **Clinical Course:** The rash often appears during fever spikes in the late afternoon and may precede the onset of joint manifestations by many months. It is sometimes accompanied by serositis and neutrophilic panniculitis.

#### Miscellaneous Cutaneous Findings
*   **[[Rheumatic Fever|Palmar erythema]]:** A diffuse redness on the thenar eminence and hypothenar eminence of the palms, reflecting increased microvascular blood flow.

> [!warning] Diagram Alert
> flowchart showing the clinical classification of rheumatoid arthritis dermatoses branching into nodules, vasculitis, and reactive inflammatory dermatoses

---

### Summary of Rheumatoid Dermatoses

| Dermatosis Type | Primary Morphology | Characteristic Location | Clinical Significance |
| :--- | :--- | :--- | :--- |
| **Rheumatoid Nodules** | Firm, skin-colored subcutaneous nodules | Ulnar border of forearm, elbows | Indicates severe, seropositive RA |
| **Rheumatoid Vasculitis** | [[Hemorrhagic Disorders\|Purpura]], vasculitic ulcers, finger-tip infarcts | Lower extremities, digits | Indicates severe systemic involvement |
| **Still's Disease Eruption** | Salmon-pink, evanescent macules | Trunk, extremities | Correlates with fever spikes |
| **Rheumatoid Neutrophilic Dermatosis** | Urticarial plaques | Extensor extremities | Reactive inflammatory process |
| **Pyoderma Gangrenosum** | Rapidly expanding ulcer with undermined borders | Lower legs | High morbidity, requires [[immunosuppression]] |

---

### Mnemonic for Rheumatoid Arthritis Skin Findings

To easily remember the spectrum of RA-associated skin lesions, think of **"RNs VIP"**:
*   **R** - **Rheumatoid nodules**
*   **N** - **Neutrophilic dermatoses** (e.g., rheumatoid neutrophilic dermatosis, pyoderma gangrenosum)
*   **V** - **[[Vasculitis]]** (ulcers, purpura, [[livedo reticularis]])
*   **I** - **Infarcts** (tiny finger-tip infarcts)
*   **P** - **Palmar erythema** (and palisaded neutrophilic and granulomatous dermatitis)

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
