---
status: pending
tags: []
subject: Psychiatry
topic: Sex And Related Disorders
up: 122
---

# Fetishism

# Fetishism and Fetishistic Disorder

## Overview and Core Concepts
**Fetishism** is a paraphilia (a variation in sexual preference) characterized by intense and recurrent sexual arousal derived solely or predominantly from nonliving objects or a highly specific focus on nongenital body parts. 

The word *fetish* implies a "magical" quality, indicating that the nonliving object psychologically and magically becomes phallic or serves as the central focal point of sexual arousal for the individual. 

It is crucial in psychiatric practice to differentiate between a *paraphilia* and a *paraphilic disorder*:
*   **Fetishistic Behavior (Paraphilia):** Having a fetish is a variation in sexual interest. Many individuals incorporate fetishes into their sexual lives without suffering. If the behavior does not cause the individual clinically significant distress or psychosocial impairment, it is simply a fetish, *not* a mental disorder.
*   **Fetishistic Disorder:** This diagnosis is strictly reserved for individuals whose paraphilic urges, fantasies, or behaviors cause significant distress, interfere with occupational and social functioning, or entail personal harm or risk of harm to others.

## Clinical Presentation and Features
The manifestation of fetishism is highly varied but generally follows specific patterns of attraction and behavior:
*   **Common Objects:** The most frequently eroticized nonliving objects are intimately associated with the human body, such as female undergarments (bras, underpants), footwear (shoes, boots), stockings, and gloves. 
*   **Textures:** Certain tactile materials and textures are frequently the focus of the fetish, most notably rubber, plastic, leather, silk, or fur.
*   **Partialism:** This refers to an exclusive sexual focus on a nongenital body part. The most commonly reported fetish interest in this category is feet and toes, followed by hair. While Partialism was previously considered a "paraphilia not otherwise specified," it is now formally subsumed under the diagnosis of Fetishistic Disorder in the DSM-5.
*   **Multisensory Experience:** The clinical presentation is often multisensory. Individuals may hold, taste, rub, insert, or smell the fetish object while masturbating. Alternatively, they may demand that a sexual partner wear the specific object or garment during sexual encounters to achieve arousal and orgasm.
*   **Collecting:** Individuals with this disorder frequently acquire extensive collections of their highly desired fetish objects, sometimes resorting to stealing them (e.g., stealing used underwear), which can lead to legal consequences.

## Epidemiology and Demographics
*   **Gender Disparity:** Fetishism is reported almost exclusively in males. It is nearly completely absent among females in clinical samples.
*   **Prevalence:** The true prevalence of fetishistic disorder remains unknown because the data largely stems from case series and individuals are often reluctant to disclose these behaviors. However, in nonclinical samples evaluating general paraphilic interests, elements of fetishism are relatively common. 

## DSM-5 Diagnostic Criteria (302.81) and ICD-10 (F65.0)

| DSM-5 Criteria | Clinical Description |
| --- | --- |
| **Criterion A** | Over a period of at least 6 months, recurrent and intense sexual arousal from either the use of nonliving objects or a highly specific focus on nongenital body part(s), as manifested by fantasies, urges, or behaviors. |
| **Criterion B** | The fantasies, sexual urges, or behaviors cause clinically significant distress or impairment in social, occupational, or other important areas of functioning. |
| **Criterion C** | The fetish objects are not limited to articles of clothing used in cross-dressing (as seen in transvestic disorder) or devices specifically designed for the purpose of tactile genital stimulation (e.g., a vibrator). |
| **Diagnostic Specifiers** | **Target Focus:** <br> • Body part(s) <br> • Nonliving object(s) <br> • Other. <br><br> **Course/Environment:** <br> • In a controlled environment (e.g., living in an institution where opportunities to engage in the behavior are restricted) <br> • In full remission (no distress or impairment for at least 5 years in an uncontrolled environment). |

## Differential Diagnosis
Because paraphilias often co-occur (cross over) in the same patient, differentiating the primary driver of the sexual arousal is key. 

| Condition | Key Differentiating Features |
| --- | --- |
| **Fetishistic Behavior (No Disorder)** | • The individual uses a fetish object for sexual arousal but experiences no clinically significant distress or psychosocial impairment. <br> • Example: A partner successfully incorporating foot kissing or smelling as an enjoyable, consenting element of foreplay without dysfunction. |
| **Transvestic Disorder** | • Sexual arousal is derived specifically from wearing the clothes of the opposite sex (cross-dressing) to create the appearance of the opposite sex. <br> • In fetishism, the object is not limited exclusively to cross-dressing apparel, and the goal is not to adopt the gender expression of the opposite sex. |
| **Sexual Masochism Disorder** | • If an individual fantasizes about or engages in forced cross-dressing and is primarily sexually aroused by the domination, pain, or humiliation associated with the act, sexual masochism is the appropriate diagnosis rather than fetishism. |

## Course and Prognosis
*   **Onset:** The earliest signs of a fetish often develop prior to adolescence or during puberty. 
*   **Trajectory:** Once established, fetishistic disorder tends to follow a continuous and chronic course throughout the lifespan. The intensity and frequency of the urges, fantasies, and behaviors typically fluctuate over time. 

## Mnemonic for Fetishistic Disorder: S.H.O.E.S.
To easily remember the core criteria and features of Fetishistic Disorder for exams, use the mnemonic **S.H.O.E.S.** (fitting, since shoes are a very common fetish object!):

*   **S** - **Six** months minimum duration of intense recurrent arousal.
*   **H** - **Human** body parts (nongenital, i.e., partialism) or nonliving objects are the focus.
*   **O** - **Occupational** or social distress/impairment is required to label it a *disorder*.
*   **E** - **Exclusively** (or almost exclusively) seen in males.
*   **S** - **Separated** from transvestic disorder (not just cross-dressing) and sex toys (not designed for genital stimulation like vibrators).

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
