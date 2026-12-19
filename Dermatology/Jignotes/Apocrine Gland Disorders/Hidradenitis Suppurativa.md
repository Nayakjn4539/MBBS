---
status: pending
tags: []
subject: Dermatology
topic: Apocrine Gland Disorders
up: 200
---


# Hidradenitis Suppurativa (HS)

## Definition and Overview
**Hidradenitis suppurativa** is a chronic, recurrent inflammatory disease characterized by the formation of [[abscesses]], sinus tracts, and extensive scarring. 
*   **Primary site of inflammation:** The disease primarily affects the terminal hair follicle rather than the apocrine gland itself. The inflammatory process secondarily engulfs the apocrine glands.
*   **Terminology:** It is part of the hair follicle occlusion disease spectrum. Plewig uses the unifying term **"dissecting terminal folliculitis"** to group hidradenitis suppurativa, acne keloidalis nuchae, pilonidal sinus, and dissecting cellulitis of the scalp.
*   **Demographics:** It is a postpubertal process affecting approximately 1% of the population. It is four times more common in women than in men, although severe debilitation occurs more often in men.

## Etiology and Pathogenesis
*   **Pathophysiology:** The initiating event is unknown, but the process begins with terminal follicle hyperkeratosis. This leads to the rupture of the follicular epithelium, releasing [[Keratinocytes|keratin]], sebum, bacteria, and hairs into the dermis. The resulting profound inflammatory response engulfs the apocrine gland, leading to rupture of the overlying skin, [[fibrosis]], and sinus tract formation.
*   **Genetics:** An autosomal dominant inherited form exists. Mutations in the **gamma-secretase genes** (*NCSTN*, *PSENEN*, and *PSEN1*) have been identified. Patients with these mutations often exhibit severe and extensive disease, with onset sometimes before age 13.
*   **Secondary Infection:** Sterile abscesses are characteristic of the disease itself, but secondary bacterial infections with *[[Staphylococcus aureus]]*, *[[Streptococcus pyogenes]]*, and various gram-negative organisms frequently occur.
*   **Exacerbating Factors:** Mechanical friction (often worsened by obesity), bacterial infection, heat, and smoking.

## Clinical Features
*   **Locations:** The disease primarily occurs in folded, intertriginous areas of the skin that contain both terminal hairs and apocrine glands.
    *   *Most frequent site overall:* Axilla.
    *   *Favored in women:* Inguinal area and submammary area.
    *   *Favored in men:* Buttocks, perianal area, and atypical areas (e.g., retroauricular region, trunk). Men also have a higher incidence of associated acne and pilonidal cysts.
*   **Lesion Morphology:** 
    *   Begins as tender, firm, red nodules.
    *   Rapidly progress to become fluctuant and painful abscesses.
    *   Rupture and suppuration follow, discharging a thick, viscous, mucoid, and often malodorous suppurative material.
    *   Evolution into honeycombed, fistulous sinus tracts that run horizontally just underneath the skin surface (detectable with a probe).
    *   Healing results in dense fibrotic scars. The course is protracted, with recurrent lesions forming as older areas heal.

## Comorbidities and Syndromes
*   Obesity
*   [[Metabolic syndrome]]
*   [[Inflammatory bowel disease]] (IBD)
*   [[Polycystic ovarian syndrome]] (PCOS)
*   **PASH syndrome**: [[Adnexal Tumours|Pyoderma gangrenosum]], acne, and suppurative hidradenitis.
*   **PASS syndrome**: Similar to PASH but includes spondyloarthropathy.

## Complications
*   **[[Squamous cell carcinoma]] (SCC):** A serious complication occurring after an average of 19 years of active disease. Any new ulceration or thickening in a skin crease should be carefully evaluated, as metastasis can be fatal.
*   **Pyoderma gangrenosum:** Lesions may complicate HS, presenting as rapidly expanding, painful ulcers with undermined edges. They occur a median of 19 years after HS onset and can be located within or distant from the HS sites.
*   **[[Lymphedema]]:** Significant lymphedema of the penis and groin can occur, altering anatomy and making examination difficult.
*   **Fistulas:** Urethral, vesical, and rectal [[fistulas]].
*   **Other systemic complications:** [[Interstitial keratitis]], spondyloarthropathy, [[Definition and Classification of Anemia|anemia]], hypoproteinemia, and [[amyloidosis]].

## Differential Diagnosis
*   Common [[furuncles]] (typically unilateral)
*   Bartholin abscess
*   [[Scrofuloderma]]
*   [[Actinomycosis]]
*   [[Granuloma inguinale]]
*   [[Lymphogranuloma venereum]]

## Management and Treatment
Management is challenging and tailored to disease severity.
*   **General and Preventive Measures:**
    *   Daily cleansing with chlorhexidine gluconate solution or benzoyl peroxide wash.
    *   Laser hair removal in unaffected sites to prevent new lesions.
    *   Reduction of mechanical friction (loose-fitting clothing).
    *   Weight loss in obese patients.
    *   Smoking cessation.
    *   Avoidance of excessive sweating (heat avoidance, topical aluminum chloride, or botulinum toxin A injections).
*   **Medical Therapy:**
    *   *Early lesions:* Intralesional steroid therapy combined with topical [[clindamycin]] or oral [[doxycycline]] / [[minocycline]].
    *   *Long-term suppression:* Oral [[tetracyclines]], [[amoxicillin]], trimethoprim-sulfamethoxazole (TMP-SMX), or [[dapsone]].
    *   *Severe/Recalcitrant disease:* A combination of oral clindamycin and [[rifampin]] (300 mg twice daily each for 2–4 months) is highly effective.
    *   *Biologics:* [[Immunosuppressants|TNF-alpha inhibitors]] (e.g., [[Adalimumab]], [[Infliximab]]) are used for moderate to severe disease, often combined with surgical intervention.
    *   *Severe acute flares:* Admission and treatment with intravenous [[ertapenem]] can calm the disease to allow for outpatient oral management.
    *   *Oral retinoids:* Isotretinoin may be utilized in some cases.
*   **Surgical Intervention:**
    *   *Contraindication:* Simple incision and drainage is strongly discouraged as it does not prevent recurrence.
    *   *Definitive surgery:* Marsupialization or complete excision of sinus tracts is often necessary to limit chronic inflammation.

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
