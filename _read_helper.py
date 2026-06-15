import os
os.chdir(os.path.dirname(__file__) or '.')
path = 'frontend/src/components/HomePage.vue'
with open(path, encoding='utf-8') as f:
    text = f.read()
old = 'button class="btn btn-dark" @click="$emit(\'navigate\', \'contact\')">\u8054\u7cfb\u6d77\u6e7e\u5de5\u7a0b\u5e08</button>'
new = 'button class="btn btn-solid" @click="$emit(\'navigate\', \'contact\')">\u8054\u7cfb\u6d77\u6e7e\u5de5\u7a0b\u5e08</button>'
if old not in text:
    print('OLD NOT FOUND')
else:
    text = text.replace(old, new, 1)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)
    print('patched')
