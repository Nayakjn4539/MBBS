---
status: pending
tags: []
subject: Dermatology
topic: Granulomatous Disorders
up: 302
---

# Sarcoidosis

Sarcoidosis is a multisystem granulomatous disorder of unknown etiology characterized by the formation of noncaseating granulomas in affected organs. While the lungs are the most commonly involved organ, cutaneous and other systemic manifestations are prominent and often aid in securing the diagnosis.

#### Cutaneous Manifestations of Sarcoidosis
Cutaneous lesions can be divided into specific (containing granulomas on biopsy) and non-specific (reactive patterns without granulomas). 

> [!warning] Diagram Alert
> Clinical photograph showing a patient with reddish-violaceous plaques of lupus pernio on the nose and cheeks

![Lupus Pernio nose and cheeks real image|594](https://thumb.wikimedia.org/wikipedia/commons/thumb/e/e7/Lupus_pernio_01.jpg/250px-Lupus_pernio_01.jpg)
*   **Lupus Pernio**: The most characteristic chronic specific lesion of sarcoidosis. It presents as indurated, reddish-violaceous plaques and nodules on the central portion of the face (nose, cheeks, lips, and ears). It is highly correlated with chronic fibrotic systemic sarcoidosis, particularly pulmonary fibrosis, upper respiratory tract involvement, and lytic bone cysts of the phalanges.
*   **Maculopapular Eruptions and Plaques**: Flat-surfaced, slightly elevated plaques most frequently appear symmetrically on the cheeks, limbs, and trunk. Involvement of the scalp can lead to permanent scarring alopecia.
*   **Scar Sarcoidosis**: Infiltration of old scars, tattoos, or sites of prior trauma with sarcoidal granulomas.
*   **Ulcerative Sarcoidosis**: A rare variant (about 0.5% of cases) that predominantly affects the lower extremities. 
*   **[[Erythema Nodosum]]**: The most common non-specific cutaneous finding. It presents as painful, tender, red nodules on the anterior shins and indicates an acute, often self-limiting form of the disease.
*   **Mucosal Lesions**: Pinhead-sized papules that fuse into flat plaques on the hard palate, buccal mucosa, or lips. Gingival infiltration can cause **strawberry gums**, mimicking [[Giant Cell Arteritis|Wegener's granulomatosis]].

#### Systemic Manifestations
Sarcoidosis can involve virtually every internal organ.
*   **Pulmonary System**: The most common site of involvement, classically presenting with bilateral hilar lymphadenopathy and interstitial lung disease.
*   **Ocular System**: Involvement correlates highly with systemic disease. Includes [[anterior uveitis]], conjunctival nodules, and [[Optic Neuritis]] (a medical emergency resulting in loss of vision or color vision).
*   **[[Hepatobiliary System]]**: Blind [[liver biopsy]] reveals hepatic granulomas in 60% of patients, which may lead to [[Chronic Liver Disease|hepatomegaly]], elevated [[alkaline phosphatase]], and occasionally [[portal hypertension]].
*   **Renal System**: [[Hypercalcemia]] and subsequent nephrolithiasis occur due to [[macrophages]] within the granulomas expressing abundant 25-hydroxyvitamin D-1α-hydroxylase. This enzyme inappropriately converts 25-hydroxyvitamin D to its active form, 1,25-dihydroxyvitamin D.
*   **Musculoskeletal System**: Bone cysts (punched-out, lytic lesions) in the phalanges of the hands and feet are frequently seen in chronic disease, especially alongside lupus pernio.
*   **Cardiac System**: Occurs in 5% of clinical cases. Baseline electrocardiogram is recommended as it can lead to fatal [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]] and [[heart failure]].

#### Classical Sarcoidosis Syndromes

| Syndrome | Clinical Features | Disease Course |
| :--- | :--- | :--- |
| **Löfgren's syndrome** | Bilateral hilar lymphadenopathy, erythema nodosum, [[fever]], and polyarthritis | Acute, highly likely to spontaneously resolve |
| **Heerfordt syndrome** | [[Anterior Uveitis\|Uveitis]], parotid gland enlargement, fever, and facial nerve palsy | Subacute, lasts 2–6 months if untreated |
| **Mikulicz syndrome** | Bilateral painless enlargement of the parotid glands, submandibular glands, sublingual glands, and lacrimal glands | Chronic |

> **Mnemonic for Löfgren's syndrome:** **L**öfgren **H**as **A**n **E**xtra **F**ever
> *   **L**öfgren
> *   **H**ilar adenopathy (bilateral)
> *   **A**rthritis
> *   **E**rythema nodosum
> *   **F**ever

> **Mnemonic for Heerfordt syndrome:** **U**veo**P**arotid **F**ever
> *   **U**veitis
> *   **P**arotid enlargement
> *   **F**acial nerve palsy
> *   **F**ever

#### Histopathology
The histologic hallmark of sarcoidosis across all affected tissues is the **naked tubercle**. 
*   This consists of circumscribed collections of large, pale-staining epithelioid histiocytes surrounded by a remarkably sparse rim of [[lymphocytes]].
*   Multinucleate giant cells are present and may contain characteristic cytoplasmic inclusions: star-shaped **asteroid bodies** or concentrically laminated **Schaumann bodies**.

> [!warning] Diagram Alert
> Histopathology slide showing a naked tubercle composed of epithelioid histiocytes and a Langhans giant cell containing a star-shaped asteroid body

#### Diagnosis and Investigations
Diagnosis requires compatible clinical features, histopathologic demonstration of noncaseating granulomas, and exclusion of other causes.
*   **Diascopy**: Applying pressure with a glass slide to cutaneous lesions reveals a characteristic yellowish-brown **apple jelly nodule** appearance.
*   **Imaging**: 
    *   Chest radiograph to assess for hilar adenopathy.
    *   **Gallium scan** patterns provide presumptive evidence:
        *   **Panda sign**: Increased radioactive uptake in the [[nasopharynx]], lacrimal glands, and parotid glands.
        *   **Lambda sign**: Increased uptake in the paratracheal lymph nodes.
*   **Biopsy Sites**: Skin biopsy, conjunctival biopsy (positive in 50% of patients), or blind biopsy of the minor salivary glands.

#### Drug-Induced Sarcoidosis
Various immunomodulatory medications can paradoxically trigger systemic sarcoidosis and cutaneous sarcoidosis:
*   **Tumor necrosis factor inhibitors**: [[Etanercept]], [[adalimumab]], and [[infliximab]].
*   **Interferon alfa**: Often used for [[Hepatitis C|hepatitis C virus]] infection (especially combined with [[ribavirin]]). Resolves in 80% of cases upon discontinuation.
*   **[[Ritonavir|Highly active antiretroviral therapy]]**: Can unmask sarcoidosis through an [[immune reconstitution inflammatory syndrome]] in HIV patients.
*   **Targeted therapies**: Alemtuzumab, vemurafenib (BRAF inhibitor), and ipilimumab.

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
