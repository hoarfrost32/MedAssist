import json
import csv
import re
import functools

regexes = [
    re.escape(
        r"""var s_context; s_context= s_context || {}; s_context['wb.modimp'] = 'vidfloat'; if(webmd.useragent && webmd.useragent.ua.type === 'desktop'){ webmd.ads2.disable Initial Load(); webmd.ads2.disable Ads Init = true; $(function() { webmd.p.pim.increment(); $('.responsive-video-container').insert After('.module-social-share-container'); require(['video2/1/responsive-player/video-loader'], function(video Loader) { video Loader.init({ autoplay: webmd.useragent.ua.type === 'desktop' && ! !s_sensitive, chron ID: $('article embeded_module[type=video][align=top]:eq(0)').attr('chronic_id'), continuous Play: true, cp Options: { flyout: true }, display Ads: true, mode: 'in-article', sticky: true }) }); }); } else { $(function(){ $('.responsive-video-container').remove(); }); } """
    ),
    r"var s_context.+; \}\); \} ",
    r"var ia.+\}\); \}\);",
    r"var ia.+require\(\['ia-modules/1/ia-modules\.min'\]\);",
]

compiled_regexes = list(map(re.compile, regexes))


def main():
    with open("train_webmd_squad_v2_full.json") as f:
        d = json.load(f)
    idx = 0
    with open("cleaned.csv", "w") as f:
        writer = csv.writer(f)
        for page in d["data"]:
            for para in page["paragraphs"]:
                context = para["context"]
                for r in compiled_regexes:
                    context = r.sub("", context)
                writer.writerow([idx, "".join(["passage: ", context])])
                idx += 1


if __name__ == "__main__":
    main()
