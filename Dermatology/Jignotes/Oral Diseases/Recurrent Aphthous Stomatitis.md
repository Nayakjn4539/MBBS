---
status: pending
tags: []
subject: Dermatology
topic: Oral Diseases
up: 310
---

# Recurrent Aphthous Stomatitis

### Definition and Epidemiology
Recurrent aphthous stomatitis (RAS), commonly referred to as canker sores or aphthosis, is a painful and recurrent inflammatory disease of the oral mucous membrane. It represents the most common lesion of the oral mucosa, affecting 10% to 20% of the general population. The onset of the disease typically occurs during the second or third decade of life. 

### Clinical Features
The condition begins as small, red, discrete, or grouped papules that rapidly break down into necrotizing ulcerations within a few hours. These lesions are characteristically located on the nonkeratinized mucosal epithelium. In decreasing order of frequency, they appear on the buccal mucosa, labial mucosa, edges of the [[tongue]], buccal and lingual sulci, and the soft palate. The ulcers are notoriously tender and can become painful enough to interfere with speech and mastication. 

> [!warning] Diagram Alert
> Line drawing showing the typical distribution of aphthous ulcers on the nonkeratinized mucosa, highlighting the buccal mucosa, labial mucosa, and lateral tongue edges

There are three major clinical variants of aphthous stomatitis:

| Variant | Size | Morphological Characteristics | Clinical Course |
| :--- | :--- | :--- | :--- |
| **Minor Aphthae** | 3-10 mm (mostly ~5 mm) | Round, shallow, white ulcers covered by a grayish membrane and surrounded by a hyperemic ring. Occur in numbers of 1 to 5 per attack. | Involute in 1 to 2 weeks without scarring. |
| **Major Aphthae** (Sutton's disease / Periadenitis mucosa necrotica recurrens) | >10 mm | Begins as a shotlike nodule that breaks down into a sharply circumscribed ulcer with a deeply punched-out crater. Often found in the faucial pillars or [[oropharynx]]. | Persists for 2 to 12 weeks and heals with a soft, pliable scar. New lesions may appear before older ones heal. |
| **Herpetiform Aphthae** | 1-3 mm | Small pinpoint lesions that are grouped together and eventually merge into a coalescing larger plaque. | Can take 1 to 4 weeks to resolve. |

### Etiology and Triggers
The true etiology remains unknown, but it is postulated to be a delayed hypersensitivity response. While outbreaks occur spontaneously, many patients experience recurrences precipitated by specific factors. 

*Mnemonic to remember common triggers of RAS:* **STITCH**
*   **S**tress: Emotional stress.
*   **T**rauma: Local trauma including self-biting and dental procedures.
*   **I**njury: Toothbrush injury.
*   **T**art/Spicy Foods: Dietary triggers like citrus, fresh pineapple, walnuts, and spicy foods.
*   **C**hanges in Hormones: Hormonal fluctuations in women, such as those during [[menstruation]], pregnancy, [[menarche]], and [[menopause]].
*   **H**eredity: Familial predisposition, sometimes referred to as familial epidemic aphthosis. 
*   *Other factors:* Allergies can also trigger outbreaks.

### Histopathology
Histologically, the lesion demonstrates a lymphocytic inflammatory infiltration. Occasional plasma cells and [[Neutrophil Structure and Function|eosinophils]] may also be observed within the infiltrate. 

### Differential Diagnosis
The diagnosis of RAS is largely clinical, but it must be carefully differentiated from other ulcerative conditions of the [[oral cavity]]:
*   **Viral Infections:** Primary [[herpes simplex virus]] (HSV) gingivostomatitis, recurrent intraoral HSV, and herpangina. *Clinical pearl: Recurrent intraoral HSV almost exclusively involves attached mucosa (fixed to bone), whereas RAS involves nonattached mucosa*.
*   **Autoimmune/Vesiculobullous Diseases:** [[Pemphigus vulgaris]], cicatricial pemphigoid, [[erythema multiforme]], and [[lichen planus]].
*   **Infections:** Mucous patches of early syphilis and [[candidiasis]].
*   **Nutritional Deficiencies:** Avitaminoses, particularly [[Vitamin B3|pellagra]] and [[scurvy]]. 
*   **Other:** Vincent angina.

### Associated Systemic Syndromes
When aphthous-like ulcers present in neonates or young children, underlying autoinflammatory syndromes should be strongly considered. 
*   **PFAPA syndrome (Periodic fever, aphthous stomatitis, pharyngitis, and adenopathy):** Characterized by high fevers (>40°C) recurring at regular intervals every 2 to 8 weeks (strikingly every 4 weeks). Fevers last 4 to 6 days and are associated with aphthous stomatitis (70%), pharyngitis (72%), and cervical adenitis (88%). The disease begins before age 5, is non-familial, and children are completely well between episodes. It responds rapidly to small doses of prednisone and may be cured by [[tonsillectomy]]. SPAG7 is a recognized candidate gene.
*   **Other Periodic Fever Syndromes:** Familial Mediterranean fever, TRAPS (TNF receptor–associated periodic syndrome), Hyperimmunoglobulinemia D with periodic fever, PAPA syndrome, and DIRA syndrome all share a predisposition to oral ulcerations.

### Management
*   **Conservative Measures:** Standard minor ulcers usually heal spontaneously. Symptoms can be managed with twice-daily chlorhexidine mouthwashes and the restriction of triggering foods or toothpastes.
*   **Nutritional Supplementation:** Supplementation with cyanocobalamin ([[Vitamin B12]]) has been shown to improve the condition in some patients, even when their baseline serum levels are normal.
*   **Systemic Therapies:** If a patient develops frequent, severe major aphthous ulcers requiring more than a few short courses of systemic corticosteroids annually, alternative steroid-sparing oral medications may be employed. These include colchicine, [[dapsone]], or [[thalidomide]].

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
