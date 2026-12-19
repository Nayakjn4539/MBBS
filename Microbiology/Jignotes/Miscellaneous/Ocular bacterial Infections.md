---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 605
---
# Ocular Bacterial Infections

Ocular bacterial infections encompass a wide spectrum of diseases ranging from mild, self-limiting superficial inflammations to severe, sight-threatening intraocular conditions.

> [!warning] Diagram Alert
> Anatomy of the eye showing common sites of bacterial infections including the conjunctiva, cornea, eyelash follicles, and anterior chamber

#### 1. Conjunctivitis (Pink Eye)

[[Conjunctivitis]] is the inflammation of the conjunctiva, characterized by a purulent or watery discharge and crusting on the eyelashes.

- **Highly Contagious Conjunctivitis:** Caused by `Haemophilus influenzae biotype aegyptius (historically known as the `Koch-Weeks bacillus). It produces an acute, severe, and highly contagious purulent `pink eye.
- **Other Common Bacterial Causes:**
  - [[Staphylococcus aureus]]
  - `Streptococcus pneumoniae
  - [[Streptococcus pyogenes]]
  - [[Moraxella catarrhalis]]

#### 2. Ophthalmia Neonatorum

[[Ophthalmia neonatorum]] is an acute, severe `neonatal conjunctivitis acquired by the infant during passage through an infected birth canal. If left untreated, it can lead to rapid corneal ulceration and blindness.

- **Gonococcal Ophthalmia Neonatorum:** Caused by [[Neisseria gonorrhoeae]]. Presents with a hyper-acute, copious, and `purulent discharge typically appearing 2-5 days after birth.
- **Chlamydial Ophthalmia Neonatorum:** Caused by [[Chlamydia trachomatis]] (serotypes D-K). Known as [[Chlamydial Conjunctivitis#Inclusion Conjunctivitis|inclusion conjunctivitis]] of the newborn.

> **Mnemonic:** Causes of `Ophthalmia neonatorum`
> **G**o **C**atch **B**abies!
> **G** = `Gonococcus (*N. gonorrhoeae*)
**C** = Chlamydia (_C. trachomatis_ D-K)
**B** = `Bacteria (Other typical flora)

#### 3. Trachoma

[[Trachoma]] is the most prevalent eye infection in the world and a leading cause of preventable infectious blindness.

- **Etiology:** `Chlamydia trachomatis` (Serotypes A, B, Ba, and C).
- **Pathogenesis & Clinical Features:**
  - Initial infection causes a chronic `keratoconjunctivitis, primarily affecting the upper conjunctiva.
  - **Cicatrization (Late Stage):** Recurrent infections lead to severe conjunctival scarring (`cicatrization).
  - **Pannus Formation:** New blood vessel formation over the cornea (`pannus).
  - **Entropion and Trichiasis:** The scarred conjunctiva contracts, causing the eyelashes to turn inward (entropion), leading the eyelashes to constantly rub against the cornea (`trichiasis).
  - **Blindness:** Constant friction causes `corneal opacity and eventual blindness.

> **Mnemonic:** Serotypes of _Chlamydia_ causing Trachoma
> **A**, **B**, **B**a, **C**
> **A**frica (Endemic region), **B**lindness, **C**hildren (Most commonly infected)

#### 4. Keratitis and Corneal Ulcers

[[Bacterial keratitis]] is the infection of the cornea. It is an ocular emergency as it can lead to rapid tissue destruction and permanent vision loss.

- **Pseudomonas Keratitis:** [[Pseudomonas aeruginosa]] is a major cause of aggressive `corneal ulcers, particularly in `contact lens wearers or following traumatic eye injury.
- **Other Agents:** `Staphylococcus aureus` and `Streptococcus pneumoniae`.

#### 5. Endophthalmitis and Panophthalmitis

- **Endophthalmitis:** Infection of the inner chambers of the eye, often presenting with a hypopyon (collection of pus in the anterior chamber). Frequently caused by `Pseudomonas aeruginosa` following trauma or surgery.
- **Panophthalmitis:** Extensive, purulent inflammation involving all structures of the eye. Opportunistic pathogens like [[Bacillus cereus]] and `Bacillus subtilis can cause this rapidly destructive infection following penetrating trauma.

#### 6. Eyelid and Gland Infections

- **Stye (Hordeolum):** An acute, localized abscess in the follicle of an eyelash, almost exclusively caused by `Staphylococcus aureus`.
- **Blepharitis:** Inflammation of the eyelid margins, commonly associated with `Staphylococcus aureus`.

#### 7. Oculoglandular Syndrome

- **Oculoglandular Tularemia:** Caused by [[Francisella tularensis]]. Characterized by a localized [[purulent conjunctivitis]] associated with severe `preauricular lymphadenopathy.

### Summary of Ocular Bacterial Infections

| Clinical Condition            | Most Common/Notable Causative Agent(s)                              | Key Clinical Features                                                            |
| :---------------------------- | :------------------------------------------------------------------ | :------------------------------------------------------------------------------- |
| **Conjunctivitis (Pink Eye)** | `Haemophilus influenzae biotype aegyptius`, `Staphylococcus aureus` | Purulent or watery discharge, conjunctival erythema, highly contagious.          |
| **Ophthalmia Neonatorum**     | `Neisseria gonorrhoeae`, `Chlamydia trachomatis` (D-K)              | Neonatal purulent eye discharge acquired during birth.                           |
| **Trachoma**                  | `Chlamydia trachomatis` (A, B, Ba, C)                               | Chronic conjunctivitis, `pannus`, `entropion`, `trichiasis`, blindness.          |
| **Keratitis**                 | `Pseudomonas aeruginosa`                                            | Rapidly progressive [[corneal ulcer]], highly associated with contact lenses.    |
| **Endophthalmitis**           | `Pseudomonas aeruginosa`, `Bacillus cereus`                         | Infection of inner eye, presence of `hypopyon`, post-traumatic or post-surgical. |
| **Stye (Hordeolum)**          | `Staphylococcus aureus`                                             | Tender `abscess at the eyelash follicle.                                         |
| **Oculoglandular Tularemia**  | `Francisella tularensis`                                            | Conjunctivitis accompanied by painful `preauricular lymphadenopathy`.            |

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
