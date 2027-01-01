/**
 * @file queue.c
 * @brief Implementation of a queue that supports FIFO and LIFO operations.
 *
 * This queue implementation uses a singly-linked list to represent the
 * queue elements. Each queue element stores a string value.
 *
 * Assignment for basic C skills diagnostic.
 * Developed for courses 15-213/18-213/15-513 by R. E. Bryant, 2017
 * Extended to store strings, 2018
 *
 * @author yuedaiyan <yuedaiyan2003@gmail.com>
 */

#include "queue.h"
#include "harness.h"

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/**
 * @brief Allocates a new queue
 * @return The new queue, or NULL if memory allocation failed
 */
queue_t *queue_new(void) {
    queue_t *q = malloc(sizeof(queue_t));

    if (q == NULL)
        return NULL;

    q->head = NULL;
    q->tail = NULL;
    q->size = 0;
    return q;
}

/**
 * @brief Frees all memory used by a queue
 * @param[in] q The queue to free
 */
void queue_free(queue_t *q) {
    if (q == NULL)
        return;

    list_ele_t *head = q->head;

    while (head != NULL) {
        list_ele_t *next = head->next;
        free(head->value);
        free(head);
        head = next;
    }

    free(q);
}

/**
 * @brief Attempts to insert an element at head of a queue
 *
 * This function explicitly allocates space to create a copy of `s`.
 * The inserted element points to a copy of `s`, instead of `s` itself.
 * ************************************************************************************************************************
 *
 * @param[in] q The queue to insert into
 * @param[in] s String to be copied and inserted into the queue
 *
 * @return true if insertion was successful
 * @return false if q is NULL, or memory allocation failed
 */
bool queue_insert_head(queue_t *q, const char *s) {
    if (q == NULL || s == NULL)
        return false;

    list_ele_t *newh = malloc(sizeof(list_ele_t));
    if (newh == NULL)
        return false;

    newh->value = malloc(strlen(s) + 1);
    if (newh->value == NULL) {
        // release the newly requested newh*
        free(newh);
        return false;
    }

    strcpy(newh->value, s);
    newh->next = q->head;

    q->head = newh;
    q->size++;

    // if tail* is NUll, it means this node is the first node, so let the tail*
    // point to this node
    if (q->tail == NULL)
        q->tail = q->head;

    return true;
}

/**
 * @brief Attempts to insert an element at tail of a queue
 *
 * This function explicitly allocates space to create a copy of `s`.
 * The inserted element points to a copy of `s`, instead of `s` itself.
 *
 * @param[in] q The queue to insert into
 * @param[in] s String to be copied and inserted into the queue
 *
 * @return true if insertion was successful
 * @return false if q is NULL, or memory allocation failed
 */
bool queue_insert_tail(queue_t *q, const char *s) {
    if (q == NULL || s == NULL)
        return false;

    list_ele_t *newh = malloc(sizeof(list_ele_t));
    if (newh == NULL)
        return false;

    newh->value = malloc(strlen(s) + 1);
    if (newh->value == NULL) {
        // release the newly requested newh*
        free(newh);
        return false;
    }

    strcpy(newh->value, s);
    newh->next = NULL;

    q->tail->next = newh;
    q->tail = newh;

    q->size++;

    return true;
}

/**
 * @brief Attempts to remove an element from head of a queue
 *
 * If removal succeeds, this function frees all memory used by the
 * removed list element and its string value before returning.
 *
 * If removal succeeds and `buf` is non-NULL, this function copies up to
 * `bufsize - 1` characters from the removed string into `buf`, and writes
 * a null terminator '\0' after the copied string.
 *
 * @param[in]  q       The queue to remove from
 * @param[out] buf     Output buffer to write a string value into
 * @param[in]  bufsize Size of the buffer `buf` points to
 *
 * @return true if removal succeeded
 * @return false if q is NULL or empty
 */
bool queue_remove_head(queue_t *q, char *buf, size_t bufsize) {
    if (q == NULL || q->size == 0)
        return false;

    list_ele_t *curr_node = q->head;
    q->head = q->head->next;
    q->size--;
    if (q->tail == q->head)
        q->tail = NULL;

    if (buf != NULL) {
        strncpy(buf, curr_node->value, bufsize - 1);
        buf[bufsize - 1] = '\0';
    }

    free(curr_node->value);
    free(curr_node);

    return true;
}

/**
 * @brief Returns the number of elements in a queue
 *
 * This function runs in O(1) time.
 *
 * @param[in] q The queue to examine
 *
 * @return the number of elements in the queue, or
 *         0 if q is NULL or empty
 */
size_t queue_size(queue_t *q) {
    if (q == NULL)
        return 0;

    return q->size;
}

/**
 *
 * @brief Reverse the elements in a queue
 *
 * This function does not allocate or free any list elements, i.e. it does
 * not call malloc or free, including inside helper functions. Instead, it
 * rearranges the existing elements of the queue.
 *
 * @param[in] q The queue to reverse
 */
void queue_reverse(queue_t *q) { // new version
    if (q == NULL || q->size <= 1)
        return;

    list_ele_t *one = NULL;
    list_ele_t *two = q->head;
    list_ele_t *three = q->head->next;

    while (three != NULL) {
        two->next = one;
        one = two;
        two = three;
        three = three->next;
    }

    two->next = one;
    q->tail = q->head;
    q->head = two;
}
