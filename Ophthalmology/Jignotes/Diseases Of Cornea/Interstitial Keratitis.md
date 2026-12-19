---
status: pending
tags: []
subject: Ophthalmology
topic: Diseases Of Cornea
up: 71
---
# Interstitial Keratitis
**Interstitial Keratitis (IK)** is a chronic, non-ulcerative, non-suppurative inflammation affecting chiefly the corneal stroma without primary involvement of the epithelium or endothelium. It is often associated with uveitis.

---
### Etiology and Classification
The inflammation is usually an immunologic response (antigen-antibody complex or delayed hypersensitivity) rather than direct infection, although direct invasion can occur.

**Common Causes:**
*   **Bacterial:**
    *   [[Congenital syphilis]] (Most common cause, ~90%).
    *   [[Tuberculosis]].
    *   [[Leprosy]].
    *   Lyme disease.
*   **Viral:**
    *   [[Herpes Simplex Virus]] (HSV).
    *   Herpes Zoster.
    *   Epstein-Barr Virus (EBV), Mumps, Measles.
*   **Syndromic:**
    *   Cogan's syndrome (Interstitial keratitis + Vestibular deafness + Tinnitus/Vertigo).
*   **Others:**
    *   Sarcoidosis, Onchocerciasis.

---

### Syphilitic (Luetic) Interstitial Keratitis
This is the classical form of the disease. It is usually bilateral and manifests typically between ages 5 and 15 years.

![Interstitial Keratitis](https://eyewiki-images.s3.us-east-va.perf.cloud.ovh.us/thumb/a/aa/Syphlitic_IK.jpg/257px-Syphlitic_IK.jpg)
**Pathogenesis:**
*   It is a manifestation of a local **antigen-antibody reaction**.
*   *Treponema pallidum* invades the cornea during the fetal stage and sensitizes it. Later in life, a trigger (trauma/infection) excites inflammation in this sensitized tissue.

**Clinical Features:**
It is often part of ==**Hutchinson's Triad**==:
1.  Interstitial Keratitis.
2.  Hutchinson's teeth (Peg-shaped incisors).
3.  Vestibular deafness.
![Hutchinsion's Triad|479](https://cdn.medizzy.com/gehV-DgUdi2s1weX6G9yX72hz0s=/680x547/img/posts/debf0dcd-e514-4d07-bf0d-cde5149d0707)

**Clinical Stages:**

| Stage                                   | Clinical Findings                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | Duration  |
| :-------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------- |
| **1. Progressive Stage (Infiltration)** | • Edema of endothelium and deep stroma.<br>• Ground-glass appearance of cornea.<br>• **Keratic precipitates (KPs)** on endothelium.<br>• Pain, lacrimation, photophobia, circumcorneal injection.                                                                                                                                                                                                                                                                                                                                       | ~2 weeks  |
| **2. Florid Stage (Vascularization)**   | • **Salmon Patch appearance**^[The name **"salmon patch"** was given to this condition simply because the affected area of the eye **looks exactly like the flesh of a salmon fish**]: Deep vascularization characterized by radial bundles of brush-like vessels. Due to the hazy cornea covering them, they appear dull reddish-pink.<br>![Salmon patch appearance of cornea\|207](https://pbs.twimg.com/media/GYiVB6hWgAABwT3.jpg)<br>• **Epaulet**: Heaping of conjunctiva and vessels at the limbus.<br>• Eye is acutely inflamed. | ~2 months |
| **3. Stage of Regression**              | • Inflammation resolves.<br>• Clearing of cornea starts from periphery to center.<br>• Vessels empty and persist as **Ghost vessels** (fine, opaque lines).<br>![Ghost Vessels\|210](https://eyerounds.org/atlas/pages/ghost-vessels/Ghost-vessels-5.jpg)<br>• Residual corneal opacities may remain.                                                                                                                                                                                                                                   | 1–2 years |
**Clinical Implications:**
*   **Ghost Vessels:** These persist permanently and are a diagnostic sign of past interstitial keratitis. They are non-perfused deep vessels.
*   **Uveitis:** Deep inflammation almost always involves the anterior uvea. IK is fundamentally a uveitis where the keratitis masks the underlying iridocyclitis.

---
### Tuberculous Interstitial Keratitis

Differentiating features from Syphilitic IK:
*   **Laterality:** More frequently unilateral.
*   **Location:** Usually sectorial, typically involving the **lower sector** of the cornea.
*   **Course:** Similar to syphilitic but response to treatment differs.

---
### Diagnosis

*   **Clinical:** Based on signs like ground-glass cornea, salmon patch, or ghost vessels.
*   **Serology:**
    *   **Syphilis:** VDRL (Venereal Disease Research Laboratory) and TPI ([[Treponemal tests#1. Treponema pallidum Immobilization (TPI) Test|Treponema Pallidum Immobilization]]) tests. FTA-ABS is more specific.
    *   **Tuberculosis:** Mantoux test, Chest X-ray.
    *   **Cogan's:** Audiometry for deafness.

---

### Treatment

The goal is to control inflammation and prevent scarring.

**1. Local Therapy:**
*   **Topical Corticosteroids:** (e.g., Dexamethasone 0.1%). Mainstay of treatment. Reduces inflammation and scarring; effective because the condition is allergic/immune-mediated.
*   **Cycloplegics:** (e.g., Atropine 1% ointment). To rest the ciliary body, prevent posterior synechiae, and relieve pain from associated iridocyclitis.
*   **Dark Goggles:** For photophobia.

**2. Systemic Therapy:**
*   **Syphilitic:** Systemic Penicillin (or other antisyphilitic drugs) to treat the systemic infection and prevent other lesions (e.g., neurosyphilis). *Note: Systemic antibiotics may not prevent or shorten the course of the keratitis itself as it is immune-mediated*.
*   **Tuberculous:** Systemic Antitubercular Therapy (ATT).
*   **Cogan's Syndrome:** Systemic steroids may be required for hearing loss and keratitis.

**3. Surgical Therapy:**
*   **[[Keratoplasty]]:** Penetrating keratoplasty (corneal transplantation) is indicated if dense corneal opacities persist and significantly impair vision. Prognosis is generally good.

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
